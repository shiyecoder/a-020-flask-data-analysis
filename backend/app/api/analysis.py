"""统计分析与可视化数据接口（SQL 聚合 + 内存缓存 + 中文翻译）"""
from flask import Blueprint
from sqlalchemy import func, case, cast, Integer
from app.models import db, CancerPatient
from app.utils.common import success, login_required
from app.utils.cache import cached
from app.utils.translations import tr, tr_list, tr_surgery_list

analysis_bp = Blueprint('analysis', __name__)


# ------- 公用聚合工具 -------

def _group_count(col, top=None, order_desc=True):
    """按某字段 GROUP BY COUNT，返回 [{'name','value'}]，过滤空值"""
    q = db.session.query(col, func.count(CancerPatient.id))\
        .filter(col != '', col.isnot(None)).group_by(col)
    if order_desc:
        q = q.order_by(func.count(CancerPatient.id).desc())
    else:
        q = q.order_by(col)
    if top:
        q = q.limit(top)
    return [{'name': str(r[0]), 'value': r[1]} for r in q.all()]


def _alive_rate_by(col):
    """按某字段分组的存活率：单条 SQL 聚合，返回 [{name,total,alive,rate}]"""
    alive_case = func.sum(case((CancerPatient.vital_status == 'Alive', 1), else_=0))
    rows = db.session.query(col, func.count(CancerPatient.id), alive_case)\
        .filter(col != '', col.isnot(None)).group_by(col).all()
    out = []
    for name, total, alive in rows:
        alive = int(alive or 0)
        out.append({
            'name': str(name),
            'total': int(total or 0),
            'alive': alive,
            'rate': round(alive * 100 / total, 2) if total else 0
        })
    return out


# 年龄段分桶（10 岁档）
def _age_band_expr():
    return case(
        (CancerPatient.age.is_(None), 'Unknown'),
        (CancerPatient.age < 10, '0-9岁'),
        (CancerPatient.age < 20, '10-19岁'),
        (CancerPatient.age < 30, '20-29岁'),
        (CancerPatient.age < 40, '30-39岁'),
        (CancerPatient.age < 50, '40-49岁'),
        (CancerPatient.age < 60, '50-59岁'),
        (CancerPatient.age < 70, '60-69岁'),
        (CancerPatient.age < 80, '70-79岁'),
        (CancerPatient.age < 90, '80-89岁'),
        else_='90岁以上'
    ).label('age_band')


_AGE_BAND_ORDER = ['0-9岁', '10-19岁', '20-29岁', '30-39岁', '40-49岁',
                   '50-59岁', '60-69岁', '70-79岁', '80-89岁', '90岁以上', 'Unknown']


def _age_band_count():
    expr = _age_band_expr()
    rows = db.session.query(expr, func.count(CancerPatient.id))\
        .group_by(expr).all()
    d = {r[0]: r[1] for r in rows}
    return [{'name': n, 'value': d.get(n, 0)} for n in _AGE_BAND_ORDER if d.get(n, 0) > 0]


def _age_band_alive_rate():
    expr = _age_band_expr()
    alive_case = func.sum(case((CancerPatient.vital_status == 'Alive', 1), else_=0))
    rows = db.session.query(expr, func.count(CancerPatient.id), alive_case)\
        .group_by(expr).all()
    d = {r[0]: (int(r[1] or 0), int(r[2] or 0)) for r in rows}
    out = []
    for n in _AGE_BAND_ORDER:
        if n not in d:
            continue
        total, alive = d[n]
        out.append({'name': n, 'total': total, 'alive': alive,
                    'rate': round(alive * 100 / total, 2) if total else 0})
    return out


# ==================== 首页仪表盘 ====================
@cached(ttl=600)
def _dashboard_data():
    total = db.session.query(func.count(CancerPatient.id)).scalar() or 0
    alive_q = func.sum(case((CancerPatient.vital_status == 'Alive', 1), else_=0))
    dead_q = func.sum(case((CancerPatient.vital_status == 'Dead', 1), else_=0))
    alive, dead = db.session.query(alive_q, dead_q).one()
    years_count = db.session.query(func.count(func.distinct(CancerPatient.year_diagnosis))).scalar() or 0

    sites = tr_list(_group_count(CancerPatient.primary_site, top=10))
    year_rows = db.session.query(CancerPatient.year_diagnosis, func.count(CancerPatient.id))\
        .filter(CancerPatient.year_diagnosis.isnot(None))\
        .group_by(CancerPatient.year_diagnosis).order_by(CancerPatient.year_diagnosis).all()
    years = [{'year': r[0], 'count': r[1]} for r in year_rows]
    sexes = tr_list(_group_count(CancerPatient.sex))
    ages = _age_band_count()
    vitals = tr_list(_group_count(CancerPatient.vital_status))
    races = tr_list(_group_count(CancerPatient.race, top=8))

    return {
        'cards': {'total': total, 'alive': int(alive or 0), 'dead': int(dead or 0), 'years': years_count},
        'sites': sites, 'years': years, 'sexes': sexes,
        'ages': ages, 'vitals': vitals, 'races': races
    }


@analysis_bp.route('/dashboard', methods=['GET'])
@login_required
def dashboard():
    return success(_dashboard_data())


# ==================== 生存分析 ====================
@cached(ttl=600)
def _survival_data():
    sm_int = cast(CancerPatient.survival_months, Integer)
    bucket_expr = case(
        (sm_int <= 12, '0-12'),
        (sm_int <= 36, '13-36'),
        (sm_int <= 60, '37-60'),
        (sm_int <= 120, '61-120'),
        else_='120+'
    ).label('bk')
    alive_q = func.sum(case((CancerPatient.vital_status == 'Alive', 1), else_=0))
    dead_q = func.sum(case((CancerPatient.vital_status == 'Dead', 1), else_=0))
    rows = db.session.query(bucket_expr, alive_q, dead_q)\
        .filter(CancerPatient.survival_months != '',
                CancerPatient.survival_months.regexp_match(r'^\d+$'))\
        .group_by(bucket_expr).all()
    order = ['0-12', '13-36', '37-60', '61-120', '120+']
    bucket = {k: {'alive': 0, 'dead': 0} for k in order}
    for bk, a, d in rows:
        if bk in bucket:
            bucket[bk] = {'alive': int(a or 0), 'dead': int(d or 0)}
    labels = order
    alive = [bucket[k]['alive'] for k in labels]
    dead = [bucket[k]['dead'] for k in labels]

    km_rows = db.session.query(
        sm_int.label('m'),
        func.sum(case((CancerPatient.vital_status == 'Alive', 1), else_=0)),
        func.sum(case((CancerPatient.vital_status == 'Dead', 1), else_=0))
    ).filter(CancerPatient.survival_months != '',
             CancerPatient.survival_months.regexp_match(r'^\d+$'))\
     .group_by('m').order_by('m').all()
    total_n = sum(int(a or 0) + int(d or 0) for _, a, d in km_rows)
    km = []
    sr = 1.0
    at_risk = total_n
    for m, a, d in km_rows:
        a, d = int(a or 0), int(d or 0)
        if at_risk > 0:
            sr *= (1 - d / at_risk)
        at_risk -= (a + d)
        km.append({'month': int(m), 'rate': round(sr, 4)})
        if at_risk <= 0:
            break
    return {'labels': labels, 'alive': alive, 'dead': dead, 'km': km[:120]}


@analysis_bp.route('/survival', methods=['GET'])
@login_required
def survival():
    return success(_survival_data())


# ==================== 治疗 ====================
@cached(ttl=600)
def _treatment_data():
    return {
        'surgery': tr_list(_group_count(CancerPatient.surgery, top=10)),
        'radiation': tr_list(_group_count(CancerPatient.radiation, top=10)),
        'chemotherapy': tr_list(_group_count(CancerPatient.chemotherapy)),
    }


@analysis_bp.route('/treatment', methods=['GET'])
@login_required
def treatment():
    return success(_treatment_data())


# ==================== 分期 ====================
@cached(ttl=600)
def _stage_data():
    return {
        'ajcc': tr_list(_group_count(CancerPatient.ajcc_stage, top=15)),
        'ajccT': tr_list(_group_count(CancerPatient.ajcc_t, top=10)),
        'ajccN': tr_list(_group_count(CancerPatient.ajcc_n, top=10)),
        'ajccM': tr_list(_group_count(CancerPatient.ajcc_m, top=10)),
    }


@analysis_bp.route('/stage', methods=['GET'])
@login_required
def stage():
    return success(_stage_data())


# ==================== 组织学与分级 ====================
@cached(ttl=600)
def _histology_data():
    total = db.session.query(func.count(CancerPatient.id)).scalar() or 0
    grades = tr_list(_group_count(CancerPatient.grade, top=10))
    histos = _group_count(CancerPatient.histologic_type, top=15)
    grade_rate = tr_list(_alive_rate_by(CancerPatient.grade))
    grade_rate.sort(key=lambda x: -x['total'])
    # 各组织学类型 TOP10 按存活率
    histo_rate = _alive_rate_by(CancerPatient.histologic_type)
    histo_rate.sort(key=lambda x: -x['total'])
    histo_rate = histo_rate[:10]
    return {
        'cards': {
            'total': total,
            'grades': len(grades),
            'histologies': db.session.query(func.count(func.distinct(CancerPatient.histologic_type))).scalar() or 0,
            'topGrade': grades[0]['name'] if grades else '-',
            'topHistology': histos[0]['name'] if histos else '-',
        },
        'grades': grades, 'histologies': histos,
        'gradeRate': grade_rate, 'histoRate': histo_rate,
    }


@analysis_bp.route('/histology', methods=['GET'])
@login_required
def histology():
    return success(_histology_data())


# ==================== 大屏 - 综合 ====================
@cached(ttl=600)
def _screen_overview_data():
    total = db.session.query(func.count(CancerPatient.id)).scalar() or 0
    alive_q = func.sum(case((CancerPatient.vital_status == 'Alive', 1), else_=0))
    dead_q = func.sum(case((CancerPatient.vital_status == 'Dead', 1), else_=0))
    alive, dead = db.session.query(alive_q, dead_q).one()
    sites = db.session.query(func.count(func.distinct(CancerPatient.primary_site))).scalar() or 0

    avg_surv_q = db.session.query(func.avg(cast(CancerPatient.survival_months, Integer)))\
        .filter(CancerPatient.survival_months.regexp_match(r'^\d+$')).scalar() or 0
    try:
        avg_surv = round(float(avg_surv_q), 1)
    except Exception:
        avg_surv = 0

    top_sites = tr_list(_group_count(CancerPatient.primary_site, top=10))
    year_rows = db.session.query(CancerPatient.year_diagnosis, func.count(CancerPatient.id))\
        .filter(CancerPatient.year_diagnosis.isnot(None))\
        .group_by(CancerPatient.year_diagnosis).order_by(CancerPatient.year_diagnosis).all()
    years = [{'year': r[0], 'count': r[1]} for r in year_rows]
    sexes = tr_list(_group_count(CancerPatient.sex))
    ages = _age_band_count()
    races = tr_list(_group_count(CancerPatient.race, top=8))
    vitals = tr_list(_group_count(CancerPatient.vital_status))
    grades = tr_list(_group_count(CancerPatient.grade, top=6))

    return {
        'cards': {'total': total, 'alive': int(alive or 0), 'dead': int(dead or 0),
                  'sites': sites, 'avgSurv': avg_surv},
        'topSites': top_sites, 'years': years, 'sexes': sexes,
        'ages': ages, 'races': races, 'vitals': vitals, 'grades': grades
    }


@analysis_bp.route('/screen/overview', methods=['GET'])
@login_required
def screen_overview():
    return success(_screen_overview_data())


# ==================== 大屏 - 生存 ====================
@cached(ttl=600)
def _screen_survival_data():
    total = db.session.query(func.count(CancerPatient.id)).scalar() or 0
    alive_q = func.sum(case((CancerPatient.vital_status == 'Alive', 1), else_=0))
    dead_q = func.sum(case((CancerPatient.vital_status == 'Dead', 1), else_=0))
    alive, dead = db.session.query(alive_q, dead_q).one()
    alive, dead = int(alive or 0), int(dead or 0)
    rate = round(alive * 100 / total, 2) if total else 0

    # 分期生存率改用 AJCC（去除 summary_stage）
    stage_rate = tr_list(_alive_rate_by(CancerPatient.ajcc_stage))
    stage_rate.sort(key=lambda x: -x['total'])
    stage_rate = stage_rate[:10]

    age_rate = _age_band_alive_rate()

    sex_rate = []
    for sx in ('Male', 'Female'):
        t_q = func.count(CancerPatient.id)
        a_q = func.sum(case((CancerPatient.vital_status == 'Alive', 1), else_=0))
        t, al = db.session.query(t_q, a_q).filter(CancerPatient.sex == sx).one()
        t, al = int(t or 0), int(al or 0)
        sex_rate.append({'name': tr(sx), 'rate': round(al * 100 / t, 2) if t else 0,
                         'alive': al, 'dead': t - al})

    # 死亡患者 TOP10 原发部位（替代 cod_site）
    dead_site_rows = db.session.query(CancerPatient.primary_site, func.count(CancerPatient.id))\
        .filter(CancerPatient.vital_status == 'Dead', CancerPatient.primary_site != '')\
        .group_by(CancerPatient.primary_site)\
        .order_by(func.count(CancerPatient.id).desc()).limit(10).all()
    cods = tr_list([{'name': r[0], 'value': r[1]} for r in dead_site_rows])

    # 生存月数分布（SQL 端按 12 月分桶）
    sm_int = cast(CancerPatient.survival_months, Integer)
    bucket_idx = case(
        (sm_int >= 120, 10),
        else_=sm_int / 12
    ).label('bk')
    dist_rows = db.session.query(bucket_idx, func.count(CancerPatient.id))\
        .filter(CancerPatient.survival_months != '',
                CancerPatient.survival_months.regexp_match(r'^\d+$'))\
        .group_by(bucket_idx).all()
    surv_dist = [0] * 11
    for idx, c in dist_rows:
        try:
            i = int(idx)
        except (TypeError, ValueError):
            continue
        if 0 <= i <= 10:
            surv_dist[i] += int(c or 0)
    surv_labels = ['0-12月', '13-24月', '25-36月', '37-48月', '49-60月',
                   '61-72月', '73-84月', '85-96月', '97-108月', '109-120月', '120月以上']

    km_rows = db.session.query(
        sm_int.label('m'),
        func.sum(case((CancerPatient.vital_status == 'Alive', 1), else_=0)),
        func.sum(case((CancerPatient.vital_status == 'Dead', 1), else_=0))
    ).filter(CancerPatient.survival_months != '',
             CancerPatient.survival_months.regexp_match(r'^\d+$'))\
     .group_by('m').order_by('m').all()
    total_n = sum(int(a or 0) + int(d or 0) for _, a, d in km_rows)
    km = []
    sr = 1.0
    at_risk = total_n
    for m, a, d in km_rows:
        a, d = int(a or 0), int(d or 0)
        if at_risk > 0:
            sr *= (1 - d / at_risk)
        at_risk -= (a + d)
        km.append({'month': int(m), 'rate': round(sr, 4)})
        if at_risk <= 0:
            break

    return {
        'cards': {'total': total, 'alive': alive, 'dead': dead, 'rate': rate},
        'stageRate': stage_rate, 'ageRate': age_rate, 'sexRate': sex_rate,
        'cods': cods, 'survLabels': surv_labels, 'survDist': surv_dist,
        'km': km[:120]
    }


@analysis_bp.route('/screen/survival', methods=['GET'])
@login_required
def screen_survival():
    return success(_screen_survival_data())


# ==================== 大屏 - 诊疗 ====================
@cached(ttl=600)
def _screen_treatment_data():
    total = db.session.query(func.count(CancerPatient.id)).scalar() or 0
    surg_q = func.sum(case((CancerPatient.surgery.notin_(['', '0', '00']), 1), else_=0))
    rad_q = func.sum(case((CancerPatient.radiation == 'Beam radiation', 1), else_=0))
    chemo_q = func.sum(case((CancerPatient.chemotherapy == 'Yes', 1), else_=0))
    surg_done, rad_done, chemo_done = db.session.query(surg_q, rad_q, chemo_q).one()
    surg_done = int(surg_done or 0)
    rad_done = int(rad_done or 0)
    chemo_done = int(chemo_done or 0)

    surgeries = tr_surgery_list(_group_count(CancerPatient.surgery, top=10))
    radiations = tr_list(_group_count(CancerPatient.radiation, top=8))
    chemotherapies = tr_list(_group_count(CancerPatient.chemotherapy))

    ajcc = tr_list(_group_count(CancerPatient.ajcc_stage, top=12))
    grades = tr_list(_group_count(CancerPatient.grade, top=8))
    histos = _group_count(CancerPatient.histologic_type, top=10)

    return {
        'cards': {
            'total': total,
            'surgery': surg_done, 'surgRate': round(surg_done * 100 / total, 1) if total else 0,
            'radiation': rad_done, 'radRate': round(rad_done * 100 / total, 1) if total else 0,
            'chemo': chemo_done, 'chemoRate': round(chemo_done * 100 / total, 1) if total else 0,
        },
        'surgeries': surgeries, 'radiations': radiations,
        'chemotherapies': chemotherapies,
        'ajcc': ajcc, 'grades': grades, 'histologies': histos,
    }


@analysis_bp.route('/screen/treatment', methods=['GET'])
@login_required
def screen_treatment():
    return success(_screen_treatment_data())
