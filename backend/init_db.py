"""执行SQL文件初始化数据库"""
import os
import re
import sys
import pymysql

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import Config

SQL_FILE = os.path.join(os.path.dirname(__file__), 'sql', 'cancer_analysis_db.sql')

with open(SQL_FILE, 'r', encoding='utf-8') as f:
    sql_text = f.read()

# 去除行注释 (-- ...)
sql_text = re.sub(r'^\s*--.*$', '', sql_text, flags=re.MULTILINE)

# 先连不指定库
conn = pymysql.connect(host=Config.DB_HOST, port=Config.DB_PORT,
                       user=Config.DB_USER, password=Config.DB_PASSWORD,
                       charset='utf8mb4', autocommit=True)
cur = conn.cursor()

# 分号分隔
statements = [s.strip() for s in sql_text.split(';') if s.strip()]
print(f'共 {len(statements)} 条语句')
ok = 0
for i, stmt in enumerate(statements):
    try:
        cur.execute(stmt)
        ok += 1
    except Exception as e:
        print(f'[{i}] 失败: {str(e)[:120]}')
        print(f'    语句: {stmt[:80]}...')
cur.close()
conn.close()
print(f'执行完成: 成功 {ok} / 总 {len(statements)}')
