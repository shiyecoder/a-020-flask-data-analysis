-- ============================================================
-- 基于大数据的癌症数据分析与可视化系统 数据库脚本
-- 数据库: cancer_analysis_db
-- ============================================================
DROP DATABASE IF EXISTS cancer_analysis_db;
CREATE DATABASE cancer_analysis_db DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE cancer_analysis_db;

-- 1. 系统用户表
DROP TABLE IF EXISTS sys_user;
CREATE TABLE sys_user (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT 'user id',
    username VARCHAR(50) NOT NULL UNIQUE COMMENT 'username',
    password VARCHAR(255) NOT NULL COMMENT 'password',
    nickname VARCHAR(50) DEFAULT '' COMMENT 'nickname',
    avatar VARCHAR(255) DEFAULT '' COMMENT 'avatar url',
    email VARCHAR(100) DEFAULT '' COMMENT 'email',
    phone VARCHAR(20) DEFAULT '' COMMENT 'phone',
    sex TINYINT DEFAULT 0 COMMENT 'sex 0unknown 1male 2female',
    status TINYINT DEFAULT 1 COMMENT 'status 0disable 1enable',
    role_id INT DEFAULT 3 COMMENT 'role id',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 2. 角色表
DROP TABLE IF EXISTS sys_role;
CREATE TABLE sys_role (
    id INT AUTO_INCREMENT PRIMARY KEY,
    role_name VARCHAR(50) NOT NULL,
    role_code VARCHAR(50) NOT NULL UNIQUE,
    description VARCHAR(255) DEFAULT '',
    status TINYINT DEFAULT 1,
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 3. 菜单表
DROP TABLE IF EXISTS sys_menu;
CREATE TABLE sys_menu (
    id INT AUTO_INCREMENT PRIMARY KEY,
    parent_id INT DEFAULT 0,
    menu_name VARCHAR(50) NOT NULL,
    menu_code VARCHAR(50) DEFAULT '',
    menu_type TINYINT DEFAULT 1,
    path VARCHAR(255) DEFAULT '',
    component VARCHAR(255) DEFAULT '',
    icon VARCHAR(50) DEFAULT '',
    sort_order INT DEFAULT 0,
    visible TINYINT DEFAULT 1,
    status TINYINT DEFAULT 1,
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 4. 角色-菜单关联表
DROP TABLE IF EXISTS sys_role_menu;
CREATE TABLE sys_role_menu (
    id INT AUTO_INCREMENT PRIMARY KEY,
    role_id INT NOT NULL,
    menu_id INT NOT NULL,
    UNIQUE KEY uk_role_menu(role_id, menu_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 5. 癌症患者数据表
DROP TABLE IF EXISTS cancer_patient;
CREATE TABLE cancer_patient (
    id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id BIGINT,
    age INT DEFAULT NULL,
    age_single VARCHAR(50) DEFAULT '',
    sex VARCHAR(20) DEFAULT '',
    race VARCHAR(120) DEFAULT '',
    year_diagnosis INT DEFAULT NULL,
    primary_site VARCHAR(200) DEFAULT '',
    ajcc_stage VARCHAR(50) DEFAULT '',
    ajcc_t VARCHAR(20) DEFAULT '',
    ajcc_n VARCHAR(20) DEFAULT '',
    ajcc_m VARCHAR(20) DEFAULT '',
    surgery VARCHAR(50) DEFAULT '',
    radiation VARCHAR(100) DEFAULT '',
    chemotherapy VARCHAR(50) DEFAULT '',
    survival_months VARCHAR(20) DEFAULT '',
    vital_status VARCHAR(20) DEFAULT '',
    histologic_type VARCHAR(50) DEFAULT '',
    grade VARCHAR(100) DEFAULT '',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_year (year_diagnosis),
    INDEX idx_site (primary_site),
    INDEX idx_sex (sex),
    INDEX idx_vital (vital_status),
    INDEX idx_age (age),
    INDEX idx_grade (grade)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 6. 公告表
DROP TABLE IF EXISTS notice;
CREATE TABLE notice (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    cover VARCHAR(255) DEFAULT '',
    content TEXT,
    author VARCHAR(50) DEFAULT '',
    status TINYINT DEFAULT 1,
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 7. 登录日志表
DROP TABLE IF EXISTS sys_login_log;
CREATE TABLE sys_login_log (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) DEFAULT '',
    ip VARCHAR(50) DEFAULT '',
    status TINYINT DEFAULT 1,
    msg VARCHAR(255) DEFAULT '',
    login_time DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 初始化角色
INSERT INTO sys_role(id, role_name, role_code, description, create_time) VALUES
(1, '超级管理员', 'admin', '系统管理员，拥有所有权限', '2026-01-05 09:10:00'),
(2, '医学研究员', 'researcher', '可查看和分析数据', '2026-01-08 14:23:00'),
(3, '普通用户', 'user', '基础功能使用者', '2026-01-12 10:45:00');

-- 初始化菜单
INSERT INTO sys_menu(id, parent_id, menu_name, menu_code, menu_type, path, component, icon, sort_order, visible, create_time) VALUES
(1,  0, '数据看板',    'dashboard',     2, '/dashboard',     'views/Dashboard',         'DataLine',     1, 1, '2026-01-05 09:00:00'),
(2,  0, '癌症数据',    'patient',       1, '/patient',       'Layout',                  'FirstAidKit',  2, 1, '2026-01-05 09:00:00'),
(21, 2, '患者列表',    'patient:list',  2, '/patient/list',  'views/patient/List',      'List',         1, 1, '2026-01-05 09:00:00'),
(22, 2, '数据导入',    'patient:import',2, '/patient/import','views/patient/Import',    'Upload',       2, 1, '2026-01-05 09:00:00'),
(3,  0, '统计分析',    'analysis',      1, '/analysis',      'Layout',                  'TrendCharts',  3, 1, '2026-01-05 09:00:00'),
(31, 3, '生存分析',    'analysis:survival',2,'/analysis/survival','views/analysis/Survival','Histogram',1, 1, '2026-01-05 09:00:00'),
(32, 3, '治疗分析',    'analysis:treatment',2,'/analysis/treatment','views/analysis/Treatment','PieChart',2, 1, '2026-01-05 09:00:00'),
(33, 3, '分期分布',    'analysis:stage',  2, '/analysis/stage','views/analysis/Stage',  'DataAnalysis',3, 1, '2026-01-05 09:00:00'),
(34, 3, '组织学分级',  'analysis:histology', 2, '/analysis/histology', 'views/analysis/Histology', 'Connection',  4, 1, '2026-01-05 09:00:00'),
(7,  0, '数据大屏',    'screen',          1, '/screen',            'Layout',                    'Monitor',     6, 1, '2026-01-05 09:00:00'),
(71, 7, '综合数据大屏','screen:overview', 2, '/screen/overview',   'views/screen/Overview',     'PieChart',    1, 1, '2026-01-05 09:00:00'),
(72, 7, '生存大屏',    'screen:survival', 2, '/screen/survival',   'views/screen/Survival',     'TrendCharts', 2, 1, '2026-01-05 09:00:00'),
(73, 7, '诊疗大屏',    'screen:treatment',2, '/screen/treatment',  'views/screen/Treatment',    'DataAnalysis',3, 1, '2026-01-05 09:00:00'),
(4,  0, '公告管理',    'notice',        2, '/notice',        'views/notice/List',       'Bell',         4, 1, '2026-01-05 09:00:00'),
(5,  0, '系统管理',    'system',        1, '/system',        'Layout',                  'Setting',      5, 1, '2026-01-05 09:00:00'),
(51, 5, '用户管理',    'system:user',   2, '/system/user',   'views/system/User',       'User',         1, 1, '2026-01-05 09:00:00'),
(52, 5, '角色管理',    'system:role',   2, '/system/role',   'views/system/Role',       'UserFilled',   2, 1, '2026-01-05 09:00:00'),
(53, 5, '菜单管理',    'system:menu',   2, '/system/menu',   'views/system/Menu',       'Menu',         3, 0, '2026-01-05 09:00:00'),
(6,  0, '个人中心',    'profile',       2, '/profile',       'views/Profile',           'UserFilled',   9, 0, '2026-01-05 09:00:00');

-- 角色-菜单分配
INSERT INTO sys_role_menu(role_id, menu_id) SELECT 1, id FROM sys_menu;
INSERT INTO sys_role_menu(role_id, menu_id) VALUES
(2,1),(2,2),(2,21),(2,22),(2,3),(2,31),(2,32),(2,33),(2,34),(2,7),(2,71),(2,72),(2,73),(2,4),(2,6);
INSERT INTO sys_role_menu(role_id, menu_id) VALUES
(3,1),(3,4),(3,6);

-- 初始化用户（密码: 123456，MD5加盐：7fcbbfcb85c59f28648116ec7dddd137）
INSERT INTO sys_user(username, password, nickname, email, phone, sex, status, role_id, avatar, create_time) VALUES
('admin',     '7fcbbfcb85c59f28648116ec7dddd137', '系统管理员', 'admin@cancer.com',     '13800000001', 1, 1, 1, '', '2026-01-05 09:30:00'),
('researcher','7fcbbfcb85c59f28648116ec7dddd137', '张研究员',   'researcher@cancer.com','13800000002', 1, 1, 2, '', '2026-01-10 10:20:00'),
('zhangsan',  '7fcbbfcb85c59f28648116ec7dddd137', '张三',       'zhangsan@126.com',     '13800000003', 1, 1, 3, '', '2026-01-15 14:25:00'),
('lisi',      '7fcbbfcb85c59f28648116ec7dddd137', '李四',       'lisi@126.com',         '13800000004', 1, 1, 3, '', '2026-01-18 09:11:00'),
('wangwu',    '7fcbbfcb85c59f28648116ec7dddd137', '王五',       'wangwu@126.com',       '13800000005', 1, 1, 2, '', '2026-01-22 16:08:00'),
('zhaoliu',   '7fcbbfcb85c59f28648116ec7dddd137', '赵六',       'zhaoliu@126.com',      '13800000006', 2, 1, 3, '', '2026-02-02 11:33:00'),
('sunqi',     '7fcbbfcb85c59f28648116ec7dddd137', '孙七',       'sunqi@126.com',        '13800000007', 1, 1, 3, '', '2026-02-08 15:50:00'),
('zhouba',    '7fcbbfcb85c59f28648116ec7dddd137', '周八',       'zhouba@126.com',       '13800000008', 2, 1, 2, '', '2026-02-15 08:42:00'),
('wujiu',     '7fcbbfcb85c59f28648116ec7dddd137', '吴九',       'wujiu@126.com',        '13800000009', 1, 0, 3, '', '2026-02-20 13:21:00'),
('zhengshi',  '7fcbbfcb85c59f28648116ec7dddd137', '郑十',       'zhengshi@126.com',     '13800000010', 2, 1, 3, '', '2026-03-01 10:00:00'),
('chenyi',    '7fcbbfcb85c59f28648116ec7dddd137', '陈一',       'chenyi@126.com',       '13800000011', 1, 1, 3, '', '2026-03-08 11:15:00'),
('xuer',      '7fcbbfcb85c59f28648116ec7dddd137', '徐二',       'xuer@126.com',         '13800000012', 2, 1, 2, '', '2026-03-15 14:30:00'),
('liusan',    '7fcbbfcb85c59f28648116ec7dddd137', '柳三',       'liusan@126.com',       '13800000013', 1, 1, 3, '', '2026-03-22 09:05:00'),
('linsi',     '7fcbbfcb85c59f28648116ec7dddd137', '林四',       'linsi@126.com',        '13800000014', 1, 1, 3, '', '2026-03-28 16:40:00'),
('huangwu',   '7fcbbfcb85c59f28648116ec7dddd137', '黄五',       'huangwu@126.com',      '13800000015', 2, 1, 3, '', '2026-04-02 10:25:00'),
('huliu',     '7fcbbfcb85c59f28648116ec7dddd137', '胡六',       'huliu@126.com',        '13800000016', 1, 1, 3, '', '2026-04-08 13:50:00'),
('majiu',     '7fcbbfcb85c59f28648116ec7dddd137', '马九',       'majiu@126.com',        '13800000017', 1, 1, 3, '', '2026-04-12 09:30:00'),
('liuyi',     '7fcbbfcb85c59f28648116ec7dddd137', '刘一',       'liuyi@126.com',        '13800000018', 2, 1, 3, '', '2026-04-15 14:00:00'),
('songer',    '7fcbbfcb85c59f28648116ec7dddd137', '宋二',       'songer@126.com',       '13800000019', 1, 1, 3, '', '2026-04-18 11:20:00'),
('shensan',   '7fcbbfcb85c59f28648116ec7dddd137', '沈三',       'shensan@126.com',      '13800000020', 2, 1, 2, '', '2026-04-20 15:55:00');

-- 公告测试数据
INSERT INTO notice(title, cover, content, author, status, create_time) VALUES
('系统正式上线公告', '', '<p>癌症数据分析与可视化系统于今日正式上线，欢迎使用！</p>', '系统管理员', 1, '2026-01-10 09:30:00'),
('SEER数据集导入完成', '', '<p>已完成 SEER 公开癌症数据集导入，包含22万余条患者数据。</p>', '系统管理员', 1, '2026-01-18 14:20:00'),
('生存分析功能上线', '', '<p>新增 Kaplan-Meier 生存曲线分析功能。</p>', '张研究员', 1, '2026-02-05 10:50:00'),
('数据安全合规说明', '', '<p>所有数据均经过脱敏处理，符合医疗数据合规要求。</p>', '系统管理员', 1, '2026-02-15 11:33:00'),
('2025年Q1数据分析报告', '', '<p>第一季度癌症数据趋势分析报告已发布。</p>', '张研究员', 1, '2026-03-08 16:00:00'),
('系统维护通知', '', '<p>系统将于本周日凌晨进行例行维护。</p>', '系统管理员', 1, '2026-03-20 17:45:00'),
('新增治疗效果分析模块', '', '<p>新增手术、放疗、化疗交叉分析。</p>', '王五', 1, '2026-04-02 09:15:00'),
('用户操作手册更新', '', '<p>用户操作手册 V2.0 已发布。</p>', '系统管理员', 1, '2026-04-10 13:30:00'),
('优化首页加载速度', '', '<p>已优化首页图表加载性能。</p>', '系统管理员', 1, '2026-04-15 10:20:00'),
('TCGA数据接入计划', '', '<p>计划于下月接入TCGA基因组数据。</p>', '张研究员', 1, '2026-04-22 15:00:00');

-- 登录日志测试数据
INSERT INTO sys_login_log(username, ip, status, msg, login_time) VALUES
('admin','127.0.0.1',1,'登录成功','2026-04-10 09:11:00'),
('researcher','192.168.1.10',1,'登录成功','2026-04-12 10:33:00'),
('zhangsan','192.168.1.20',1,'登录成功','2026-04-15 14:22:00'),
('lisi','192.168.1.21',0,'密码错误','2026-04-18 16:08:00'),
('lisi','192.168.1.21',1,'登录成功','2026-04-18 16:09:00'),
('wangwu','192.168.1.22',1,'登录成功','2026-04-20 11:11:00'),
('admin','127.0.0.1',1,'登录成功','2026-04-22 08:00:00'),
('researcher','192.168.1.10',1,'登录成功','2026-04-23 13:30:00'),
('zhaoliu','192.168.1.23',1,'登录成功','2026-04-24 09:45:00'),
('sunqi','192.168.1.24',1,'登录成功','2026-04-25 10:20:00');
