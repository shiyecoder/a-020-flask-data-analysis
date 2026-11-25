"""癌症患者数据 + 公告管理"""
from flask import Blueprint, request, g
from sqlalchemy import or_
from app.models import db, CancerPatient, Notice
from app.utils.common import success, error, page_result, login_required

data_bp = Blueprint('data', __name__)


# ============ 患者数据 ============
@data_bp.route('/patient/page', methods=['GET'])
@login_required
def patient_page():
    current = int(request.args.get('current', 1))
    size = int(request.args.get('size', 10))
    sex = request.args.get('sex', '').strip()
    age_single = request.args.get('ageSingle', '').strip()
    site = request.args.get('primarySite', '').strip()
    year = request.args.get('yearDiagnosis', '').strip()
    vital = request.args.get('vitalStatus', '').strip()
    grade = request.args.get('grade', '').strip()
    pid = request.args.get('patientId', '').strip()

    q = CancerPatient.query
    if sex: q = q.filter(CancerPatient.sex == sex)
    if age_single: q = q.filter(CancerPatient.age_single == age_single)
    if site: q = q.filter(CancerPatient.primary_site.like(f'%{site}%'))
    if year: q = q.filter(CancerPatient.year_diagnosis == int(year))
    if vital: q = q.filter(CancerPatient.vital_status == vital)
    if grade: q = q.filter(CancerPatient.grade == grade)
    if pid: q = q.filter(CancerPatient.patient_id == int(pid))

    total = q.count()
    items = q.order_by(CancerPatient.id.desc()).offset((current - 1) * size).limit(size).all()
    return page_result([p.to_dict() for p in items], total, current, size)


@data_bp.route('/patient/<int:pid>', methods=['GET'])
@login_required
def patient_detail(pid):
    p = CancerPatient.query.get(pid)
    if not p:
        return error('数据不存在', 404)
    return success(p.to_dict())


@data_bp.route('/patient', methods=['POST'])
@login_required
def patient_add():
    data = request.get_json() or {}
    age_val = data.get('age')
    try:
        age_int = int(age_val) if age_val not in (None, '', 'null') else None
    except (TypeError, ValueError):
        age_int = None
    p = CancerPatient(
        patient_id=int(data.get('patientId', 0)) if data.get('patientId') else None,
        age=age_int, age_single=data.get('ageSingle', ''),
        sex=data.get('sex', ''), race=data.get('race', ''),
        year_diagnosis=int(data['yearDiagnosis']) if data.get('yearDiagnosis') else None,
        primary_site=data.get('primarySite', ''),
        ajcc_stage=data.get('ajccStage', ''),
        ajcc_t=data.get('ajccT', ''), ajcc_n=data.get('ajccN', ''), ajcc_m=data.get('ajccM', ''),
        surgery=data.get('surgery', ''), radiation=data.get('radiation', ''),
        chemotherapy=data.get('chemotherapy', ''),
        survival_months=data.get('survivalMonths', ''), vital_status=data.get('vitalStatus', ''),
        histologic_type=data.get('histologicType', ''), grade=data.get('grade', ''),
    )
    db.session.add(p)
    db.session.commit()
    return success(msg='添加成功')


@data_bp.route('/patient/<int:pid>', methods=['PUT'])
@login_required
def patient_update(pid):
    p = CancerPatient.query.get(pid)
    if not p:
        return error('数据不存在', 404)
    data = request.get_json() or {}
    field_map = {
        'patientId':'patient_id','age':'age','ageSingle':'age_single',
        'sex':'sex','race':'race','yearDiagnosis':'year_diagnosis',
        'primarySite':'primary_site','ajccStage':'ajcc_stage',
        'ajccT':'ajcc_t','ajccN':'ajcc_n','ajccM':'ajcc_m','surgery':'surgery',
        'radiation':'radiation','chemotherapy':'chemotherapy',
        'survivalMonths':'survival_months','vitalStatus':'vital_status',
        'histologicType':'histologic_type','grade':'grade',
    }
    int_keys = {'patient_id','year_diagnosis','age'}
    for k_in, k_db in field_map.items():
        if k_in in data:
            v = data[k_in]
            if k_db in int_keys:
                v = int(v) if v not in (None, '', 'null') else None
            setattr(p, k_db, v)
    db.session.commit()
    return success(msg='更新成功')


@data_bp.route('/patient/<int:pid>', methods=['DELETE'])
@login_required
def patient_delete(pid):
    p = CancerPatient.query.get(pid)
    if not p:
        return error('数据不存在', 404)
    db.session.delete(p)
    db.session.commit()
    return success(msg='删除成功')


# 选项接口（搜索条件下拉）
@data_bp.route('/patient/options', methods=['GET'])
@login_required
def patient_options():
    """返回去重的可选项（带中文标签），用于搜索下拉"""
    from app.utils.translations import tr

    def _opts(col, limit=None):
        q = db.session.query(col).distinct()
        if limit:
            q = q.limit(limit)
        return [{'label': tr(r[0]), 'value': r[0]} for r in q.all() if r[0]]

    sites = _opts(CancerPatient.primary_site, 60)
    ageSingles = _opts(CancerPatient.age_single, 100)
    sexes = _opts(CancerPatient.sex, 10)
    vitals = _opts(CancerPatient.vital_status, 10)
    races = _opts(CancerPatient.race, 20)
    stages = _opts(CancerPatient.ajcc_stage, 30)
    grades = _opts(CancerPatient.grade, 20)
    years = sorted([r[0] for r in db.session.query(CancerPatient.year_diagnosis).distinct().all() if r[0]])
    return success({'sites': sites, 'ageSingles': ageSingles, 'sexes': sexes,
                    'vitals': vitals, 'years': years, 'races': races,
                    'stages': stages, 'grades': grades})


# ============ 公告 ============
@data_bp.route('/notice/page', methods=['GET'])
@login_required
def notice_page():
    current = int(request.args.get('current', 1))
    size = int(request.args.get('size', 10))
    keyword = request.args.get('keyword', '').strip()
    q = Notice.query
    if keyword:
        q = q.filter(Notice.title.like(f'%{keyword}%'))
    total = q.count()
    items = q.order_by(Notice.id.desc()).offset((current - 1) * size).limit(size).all()
    return page_result([n.to_dict() for n in items], total, current, size)


@data_bp.route('/notice/<int:nid>', methods=['GET'])
@login_required
def notice_detail(nid):
    n = Notice.query.get(nid)
    return success(n.to_dict() if n else None)


@data_bp.route('/notice', methods=['POST'])
@login_required
def notice_add():
    data = request.get_json() or {}
    author = g.current_user.get('username', '')
    n = Notice(title=data.get('title'), cover=data.get('cover', ''),
               content=data.get('content', ''), author=author,
               status=int(data.get('status', 1)))
    db.session.add(n)
    db.session.commit()
    return success(msg='添加成功')


@data_bp.route('/notice/<int:nid>', methods=['PUT'])
@login_required
def notice_update(nid):
    n = Notice.query.get(nid)
    if not n:
        return error('公告不存在', 404)
    data = request.get_json() or {}
    for k in ['title', 'cover', 'content']:
        if k in data: setattr(n, k, data[k])
    if 'status' in data: n.status = int(data['status'])
    db.session.commit()
    return success(msg='更新成功')


@data_bp.route('/notice/<int:nid>', methods=['DELETE'])
@login_required
def notice_delete(nid):
    n = Notice.query.get(nid)
    if n:
        db.session.delete(n)
        db.session.commit()
    return success(msg='删除成功')
