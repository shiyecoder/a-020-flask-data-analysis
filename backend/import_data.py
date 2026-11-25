"""从 newcancer_data.csv 导入数据到 cancer_patient 表"""
import os
import re
import sys
import random
from datetime import datetime, timedelta
import pandas as pd
import pymysql

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import Config

CSV_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        '..', 'data', 'newcancer_data.csv')

print(f'读取CSV: {CSV_PATH}')
df = pd.read_csv(CSV_PATH, low_memory=False)
print(f'读取行数: {len(df)}')

# CSV 列 → DB 列
COL_MAP = {
    'Patient ID': 'patient_id',
    'Age recode with single ages and 90+': 'age_single',
    'Sex': 'sex',
    'Year of diagnosis': 'year_diagnosis',
    'Primary Site - labeled': 'primary_site',
    'Derived AJCC Stage Group, 7th ed (2010-2015)': 'ajcc_stage',
    'Derived AJCC T, 7th ed (2010-2015)': 'ajcc_t',
    'Derived AJCC N, 7th ed (2010-2015)': 'ajcc_n',
    'Derived AJCC M, 7th ed (2010-2015)': 'ajcc_m',
    'RX Summ--Surg Prim Site (1998+)': 'surgery',
    'Radiation recode': 'radiation',
    'Chemotherapy recode (yes, no/unk)': 'chemotherapy',
    'Survival months': 'survival_months',
    'Vital status recode (study cutoff used)': 'vital_status',
    'Race and origin recode (NHW, NHB, NHAIAN, NHAPI, Hispanic)': 'race',
    'Histologic Type ICD-O-3': 'histologic_type',
    'Grade Recode (thru 2017)': 'grade',
}

conn = pymysql.connect(host=Config.DB_HOST, port=Config.DB_PORT, user=Config.DB_USER,
                       password=Config.DB_PASSWORD, database=Config.DB_NAME, charset='utf8mb4')
cur = conn.cursor()
cur.execute('TRUNCATE TABLE cancer_patient')
conn.commit()

# 数值列
INT_COLS = {'patient_id', 'year_diagnosis'}
db_cols = list(COL_MAP.values()) + ['age', 'create_time']
placeholders = ','.join(['%s'] * len(db_cols))
sql = f"INSERT INTO cancer_patient ({','.join(db_cols)}) VALUES ({placeholders})"

# 创建时间分散：过去6个月
base_dt = datetime(2025, 11, 1)
end_dt = datetime(2026, 4, 25)
delta_days = (end_dt - base_dt).days


def parse_age(text):
    """'70 years' → 70 ; '90+ years' → 90 ; 'Unknown' → None"""
    if not text:
        return None
    m = re.match(r'^(\d+)', str(text))
    return int(m.group(1)) if m else None


batch = []
inserted = 0
for _, row in df.iterrows():
    values = []
    age_single_val = ''
    for csv_col, db_col in COL_MAP.items():
        v = row.get(csv_col, '')
        if pd.isna(v):
            v = None if db_col in INT_COLS else ''
        if db_col in INT_COLS:
            try:
                v = int(v)
            except (ValueError, TypeError):
                v = None
        else:
            v = str(v)[:200]
            if db_col == 'age_single':
                age_single_val = v
        values.append(v)
    # 派生 age 数值
    values.append(parse_age(age_single_val))
    # 随机创建时间
    rand_dt = base_dt + timedelta(days=random.randint(0, delta_days),
                                  hours=random.randint(0, 23),
                                  minutes=random.randint(0, 59))
    values.append(rand_dt.strftime('%Y-%m-%d %H:%M:%S'))
    batch.append(values)
    if len(batch) >= 2000:
        cur.executemany(sql, batch)
        conn.commit()
        inserted += len(batch)
        print(f'已插入 {inserted}')
        batch = []

if batch:
    cur.executemany(sql, batch)
    conn.commit()
    inserted += len(batch)

print(f'导入完成，共插入 {inserted} 条')
cur.close()
conn.close()
