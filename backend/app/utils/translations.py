"""英文枚举 → 中文显示映射"""

# 性别
SEX = {'Male': '男', 'Female': '女', 'Unknown': '未知'}

# 生存状态
VITAL = {'Alive': '存活', 'Dead': '死亡', 'Unknown': '未知'}

# 化疗 / 是否
YESNO = {'Yes': '是', 'No': '否', 'Unknown': '未知', 'No/Unknown': '否/未知',
         'Refused': '拒绝', 'Recommended': '建议'}

# 种族
RACE = {
    'White': '白人',
    'Black': '黑人',
    'Other (American Indian/AK Native, Asian/Pacific Islander)': '其他(印第安/亚太裔)',
    'Asian or Pacific Islander': '亚太裔',
    'American Indian/Alaska Native': '印第安/阿拉斯加原住民',
    'Unknown': '未知',
    'Non-Hispanic White': '非西班牙裔白人',
    'Non-Hispanic Black': '非西班牙裔黑人',
    'Non-Hispanic Asian or Pacific Islander': '非西班牙裔亚太裔',
    'Non-Hispanic American Indian/Alaska Native': '非西班牙裔印第安/阿拉斯加原住民',
    'Non-Hispanic Unknown Race': '非西班牙裔未知种族',
    'Non-Hispanic Other Unspecified': '非西班牙裔其他',
    'Hispanic (All Races)': '西班牙裔(所有种族)',
    'Hispanic': '西班牙裔',
}

# 分期
SUMMARY_STAGE = {
    'Localized': '局限期',
    'Regional': '区域期',
    'Distant': '远处转移',
    'In situ': '原位期',
    'Unknown/unstaged': '未分期',
    'Blank(s)': '未填写',
}

# AJCC 分期
AJCC = {
    'I': 'Ⅰ期', 'II': 'Ⅱ期', 'III': 'Ⅲ期', 'IV': 'Ⅳ期',
    'IA': 'ⅠA期', 'IB': 'ⅠB期', 'IIA': 'ⅡA期', 'IIB': 'ⅡB期',
    'IIIA': 'ⅢA期', 'IIIB': 'ⅢB期', 'IIIC': 'ⅢC期',
    'IVA': 'ⅣA期', 'IVB': 'ⅣB期', 'IVC': 'ⅣC期',
    '0': '0期', 'OCCULT': '隐性',
    'UNK Stage': '未分期', 'Blank(s)': '未填写',
    'NA': '不适用',
}

# 放疗
RADIATION = {
    'None/Unknown': '无/未知',
    'Beam radiation': '外照射',
    'Refused': '拒绝',
    'Recommended, unknown if administered': '建议(执行情况未知)',
    'Radiation, NOS  method or source not specified': '放疗(方式不明)',
    'Combination of beam with implants or isotopes': '外照射+植入/同位素',
    'Radioactive implants (includes brachytherapy) (1988+)': '放射性植入(近距离)',
    'Radioisotopes (1988+)': '放射性同位素',
}

# 来源
SOURCE = {
    'Hospital inpatient/outpatient or clinic': '医院住院/门诊',
    'Radiation Treatment Centers or Medical Oncology Centers (hosp. or non-hosp.)': '放疗/肿瘤治疗中心',
    'Laboratory only (hospital or private)': '实验室',
    'Physicians office/private medical practitioner (LMD)': '医师门诊',
    'Nursing/convalescent home/hospice': '养老院/临终关怀',
    'Autopsy only': '仅尸检',
    'Death certificate only': '仅死亡证明',
    'Other hospital outpatient units/surgery centers': '其他门诊/手术中心',
    'Unknown': '未知',
}

# 死因（部分常见）
COD = {
    'Alive': '存活',
    'Miscellaneous Malignant Cancer': '其他恶性肿瘤',
    'Diseases of Heart': '心脏病',
    'Lung and Bronchus': '肺及支气管',
    'Breast': '乳腺',
    'Colon excluding Rectum': '结肠(不含直肠)',
    'Pancreas': '胰腺',
    'Liver': '肝',
    'Stomach': '胃',
    'Prostate': '前列腺',
    'Ovary': '卵巢',
    'Esophagus': '食管',
    'Cerebrovascular Diseases': '脑血管病',
    'Chronic Obstructive Pulmonary Disease and Allied Cond': '慢性阻塞性肺病',
    'Diabetes Mellitus': '糖尿病',
    'Accidents and Adverse Effects': '意外事故',
    'Alzheimers (ICD-9 and 10 only)': '阿尔茨海默病',
    'Septicemia': '败血症',
    'Pneumonia and Influenza': '肺炎/流感',
    'Suicide and Self-Inflicted Injury': '自杀',
    'Nephritis, Nephrotic Syndrome and Nephrosis': '肾炎/肾病综合征',
    'Other Cause of Death': '其他死因',
}

# 原发部位（常见 ICD-O-3 部位代码描述）
PRIMARY_SITE = {
    'Lung and Bronchus': '肺及支气管',
    'Breast': '乳腺',
    'Prostate Gland': '前列腺',
    'Colon excluding Rectum': '结肠',
    'Urinary Bladder': '膀胱',
    'Melanoma of the Skin': '皮肤黑色素瘤',
    'Non-Hodgkin Lymphoma': '非霍奇金淋巴瘤',
    'Kidney and Renal Pelvis': '肾及肾盂',
    'Corpus and Uterus, NOS': '子宫体',
    'Pancreas': '胰腺',
    'Thyroid': '甲状腺',
    'Stomach': '胃',
    'Liver': '肝',
    'Ovary': '卵巢',
    'Brain': '脑',
    'Esophagus': '食管',
    'Cervix Uteri': '宫颈',
    'Rectum': '直肠',
    'Leukemias': '白血病',
    'Oral Cavity and Pharynx': '口腔及咽部',
    'Soft Tissue including Heart': '软组织(含心脏)',
    'Bones and Joints': '骨与关节',
    'Hodgkin Lymphoma': '霍奇金淋巴瘤',
    'Myeloma': '骨髓瘤',
    'Testis': '睾丸',
    'Larynx': '喉',
    'Anus, Anal Canal and Anorectum': '肛门/肛管',
    'Gallbladder': '胆囊',
    'Eye and Orbit': '眼及眼眶',
}

# 年龄段
AGE = {
    '00 years': '0岁', '01-04 years': '1-4岁', '05-09 years': '5-9岁',
    '10-14 years': '10-14岁', '15-19 years': '15-19岁', '20-24 years': '20-24岁',
    '25-29 years': '25-29岁', '30-34 years': '30-34岁', '35-39 years': '35-39岁',
    '40-44 years': '40-44岁', '45-49 years': '45-49岁', '50-54 years': '50-54岁',
    '55-59 years': '55-59岁', '60-64 years': '60-64岁', '65-69 years': '65-69岁',
    '70-74 years': '70-74岁', '75-79 years': '75-79岁', '80-84 years': '80-84岁',
    '85+ years': '85岁以上', '90+ years': '90岁以上', 'Unknown': '未知',
}

# 组织学分级
GRADE = {
    'Well differentiated; Grade I': '高分化(Ⅰ级)',
    'Moderately differentiated; Grade II': '中分化(Ⅱ级)',
    'Poorly differentiated; Grade III': '低分化(Ⅲ级)',
    'Undifferentiated; anaplastic; Grade IV': '未分化(Ⅳ级)',
    'T-cell': 'T细胞',
    'B-cell': 'B细胞',
    'Null cell': '裸细胞',
    'NK cell': 'NK细胞',
    'Unknown': '未知',
    'Blank(s)': '未填写',
}

# 综合映射
ALL = {}
for d in (SEX, VITAL, YESNO, RACE, SUMMARY_STAGE, AJCC, RADIATION, SOURCE,
          COD, PRIMARY_SITE, AGE, GRADE):
    ALL.update(d)

# SEER 手术主发部位编码（通用语义，其余为部位特定编码）
SURGERY = {
    '0': '未手术', '00': '未手术',
    '90': '手术(未指明)',
    '98': '不适用',
    '99': '未知',
}


def tr_surgery_list(items):
    """手术编码专用翻译：保留数字代码，仅对通用码补上说明。"""
    if not items:
        return items
    for it in items:
        if not isinstance(it, dict) or 'name' not in it:
            continue
        code = str(it['name']).strip()
        if code in SURGERY:
            it['name'] = f'{code.zfill(2)}({SURGERY[code]})'
        else:
            it['name'] = f'代码{code.zfill(2)}'
    return items


# 原发部位 ICD-O-3 代码（"Cxx.x-描述" 形式）
SITE_CODE = {
    'C00': '唇', 'C01': '舌根', 'C02': '舌', 'C03': '牙龈', 'C04': '口底',
    'C05': '腭', 'C06': '其他口腔', 'C07': '腮腺', 'C08': '其他唾液腺',
    'C09': '扁桃体', 'C10': '口咽', 'C11': '鼻咽', 'C12': '梨状窝', 'C13': '下咽',
    'C14': '其他咽部', 'C15': '食管', 'C16': '胃', 'C17': '小肠', 'C18': '结肠',
    'C19': '直肠乙状结肠', 'C20': '直肠', 'C21': '肛门/肛管', 'C22': '肝及肝内胆管',
    'C23': '胆囊', 'C24': '其他胆道', 'C25': '胰腺', 'C26': '其他消化器官',
    'C30': '鼻腔/中耳', 'C31': '鼻窦', 'C32': '喉', 'C33': '气管',
    'C34': '肺及支气管', 'C37': '胸腺', 'C38': '心脏/纵隔/胸膜',
    'C39': '其他呼吸器官', 'C40': '骨/关节(四肢)', 'C41': '骨/关节(其他)',
    'C42': '造血系统', 'C44': '皮肤', 'C47': '周围神经/自主神经',
    'C48': '腹膜后及腹膜', 'C49': '结缔组织/软组织', 'C50': '乳腺',
    'C51': '外阴', 'C52': '阴道', 'C53': '宫颈', 'C54': '子宫体',
    'C55': '子宫(部位未指定)', 'C56': '卵巢', 'C57': '其他女性生殖器',
    'C58': '胎盘', 'C60': '阴茎', 'C61': '前列腺', 'C62': '睾丸',
    'C63': '其他男性生殖器', 'C64': '肾', 'C65': '肾盂', 'C66': '输尿管',
    'C67': '膀胱', 'C68': '其他泌尿器官', 'C69': '眼及附器',
    'C70': '脑膜', 'C71': '脑', 'C72': '脊髓/颅神经', 'C73': '甲状腺',
    'C74': '肾上腺', 'C75': '其他内分泌腺', 'C76': '其他不明部位',
    'C77': '淋巴结', 'C80': '原发部位不明',
}


def _strip_site_prefix(s: str) -> str:
    """C61.9-Prostate gland → 前列腺(C61.9)"""
    import re
    m = re.match(r'^(C\d+)\.\d+-', s)
    if m and m.group(1) in SITE_CODE:
        code_part = s.split('-', 1)[0]  # C61.9
        return f'{SITE_CODE[m.group(1)]}({code_part})'
    return s


def tr(value):
    """单值翻译，未命中返回原值"""
    if value is None:
        return value
    s = str(value).strip()
    if s in ALL:
        return ALL[s]
    # 单岁年龄: "70 years" → "70岁"; "90+ years" → "90岁以上"
    import re
    m = re.match(r'^(\d+)(\+)?\s+years$', s)
    if m:
        return f"{int(m.group(1))}岁以上" if m.group(2) else f"{int(m.group(1))}岁"
    # 原发部位 ICD-O-3 代码处理
    if s.startswith('C') and len(s) > 3 and s[1].isdigit():
        return _strip_site_prefix(s)
    return s


def tr_list(items, key='name'):
    """对 [{'name':..,'value':..}] 列表批量翻译 name 字段"""
    if not items:
        return items
    for it in items:
        if isinstance(it, dict) and key in it:
            it[key] = tr(it[key])
    return items
