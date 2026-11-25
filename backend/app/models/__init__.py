"""数据库实体模型"""
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class SysUser(db.Model):
    """系统用户表"""
    __tablename__ = 'sys_user'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    nickname = db.Column(db.String(50), default='')
    avatar = db.Column(db.String(255), default='')
    email = db.Column(db.String(100), default='')
    phone = db.Column(db.String(20), default='')
    sex = db.Column(db.SmallInteger, default=0)
    status = db.Column(db.SmallInteger, default=1)
    role_id = db.Column(db.Integer, default=3)
    create_time = db.Column(db.DateTime, default=datetime.now)
    update_time = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

    def to_dict(self, with_password=False):
        from app.utils.common import fmt_time
        d = {
            'id': self.id, 'username': self.username, 'nickname': self.nickname,
            'avatar': self.avatar, 'email': self.email, 'phone': self.phone,
            'sex': self.sex, 'status': self.status, 'roleId': self.role_id,
            'createTime': fmt_time(self.create_time), 'updateTime': fmt_time(self.update_time)
        }
        if with_password:
            d['password'] = self.password
        return d


class SysRole(db.Model):
    __tablename__ = 'sys_role'
    id = db.Column(db.Integer, primary_key=True)
    role_name = db.Column(db.String(50), nullable=False)
    role_code = db.Column(db.String(50), unique=True, nullable=False)
    description = db.Column(db.String(255), default='')
    status = db.Column(db.SmallInteger, default=1)
    create_time = db.Column(db.DateTime, default=datetime.now)
    update_time = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

    def to_dict(self):
        from app.utils.common import fmt_time
        return {
            'id': self.id, 'roleName': self.role_name, 'roleCode': self.role_code,
            'description': self.description, 'status': self.status,
            'createTime': fmt_time(self.create_time), 'updateTime': fmt_time(self.update_time)
        }


class SysMenu(db.Model):
    __tablename__ = 'sys_menu'
    id = db.Column(db.Integer, primary_key=True)
    parent_id = db.Column(db.Integer, default=0)
    menu_name = db.Column(db.String(50), nullable=False)
    menu_code = db.Column(db.String(50), default='')
    menu_type = db.Column(db.SmallInteger, default=1)
    path = db.Column(db.String(255), default='')
    component = db.Column(db.String(255), default='')
    icon = db.Column(db.String(50), default='')
    sort_order = db.Column(db.Integer, default=0)
    visible = db.Column(db.SmallInteger, default=1)
    status = db.Column(db.SmallInteger, default=1)
    create_time = db.Column(db.DateTime, default=datetime.now)

    def to_dict(self):
        from app.utils.common import fmt_time
        return {
            'id': self.id, 'parentId': self.parent_id, 'menuName': self.menu_name,
            'menuCode': self.menu_code, 'menuType': self.menu_type, 'path': self.path,
            'component': self.component, 'icon': self.icon, 'sortOrder': self.sort_order,
            'visible': self.visible, 'status': self.status, 'createTime': fmt_time(self.create_time)
        }


class SysRoleMenu(db.Model):
    __tablename__ = 'sys_role_menu'
    id = db.Column(db.Integer, primary_key=True)
    role_id = db.Column(db.Integer, nullable=False)
    menu_id = db.Column(db.Integer, nullable=False)


class CancerPatient(db.Model):
    """癌症患者数据"""
    __tablename__ = 'cancer_patient'
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.BigInteger)
    age = db.Column(db.Integer)
    age_single = db.Column(db.String(50), default='')
    sex = db.Column(db.String(20), default='')
    race = db.Column(db.String(120), default='')
    year_diagnosis = db.Column(db.Integer)
    primary_site = db.Column(db.String(200), default='')
    ajcc_stage = db.Column(db.String(50), default='')
    ajcc_t = db.Column(db.String(20), default='')
    ajcc_n = db.Column(db.String(20), default='')
    ajcc_m = db.Column(db.String(20), default='')
    surgery = db.Column(db.String(50), default='')
    radiation = db.Column(db.String(100), default='')
    chemotherapy = db.Column(db.String(50), default='')
    survival_months = db.Column(db.String(20), default='')
    vital_status = db.Column(db.String(20), default='')
    histologic_type = db.Column(db.String(50), default='')
    grade = db.Column(db.String(100), default='')
    create_time = db.Column(db.DateTime, default=datetime.now)
    update_time = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

    def to_dict(self):
        from app.utils.common import fmt_time
        from app.utils.translations import tr
        return {
            'id': self.id, 'patientId': self.patient_id,
            'age': self.age, 'ageSingle': self.age_single, 'ageSingleCn': tr(self.age_single),
            'sex': self.sex, 'sexCn': tr(self.sex),
            'race': self.race, 'raceCn': tr(self.race),
            'yearDiagnosis': self.year_diagnosis,
            'primarySite': self.primary_site, 'primarySiteCn': tr(self.primary_site),
            'ajccStage': self.ajcc_stage, 'ajccStageCn': tr(self.ajcc_stage),
            'ajccT': self.ajcc_t, 'ajccN': self.ajcc_n, 'ajccM': self.ajcc_m,
            'surgery': self.surgery,
            'radiation': self.radiation, 'radiationCn': tr(self.radiation),
            'chemotherapy': self.chemotherapy, 'chemotherapyCn': tr(self.chemotherapy),
            'survivalMonths': self.survival_months,
            'vitalStatus': self.vital_status, 'vitalStatusCn': tr(self.vital_status),
            'histologicType': self.histologic_type,
            'grade': self.grade, 'gradeCn': tr(self.grade),
            'createTime': fmt_time(self.create_time), 'updateTime': fmt_time(self.update_time)
        }


class Notice(db.Model):
    __tablename__ = 'notice'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    cover = db.Column(db.String(255), default='')
    content = db.Column(db.Text)
    author = db.Column(db.String(50), default='')
    status = db.Column(db.SmallInteger, default=1)
    create_time = db.Column(db.DateTime, default=datetime.now)
    update_time = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

    def to_dict(self):
        from app.utils.common import fmt_time
        return {
            'id': self.id, 'title': self.title, 'cover': self.cover,
            'content': self.content, 'author': self.author, 'status': self.status,
            'createTime': fmt_time(self.create_time), 'updateTime': fmt_time(self.update_time)
        }


class SysLoginLog(db.Model):
    __tablename__ = 'sys_login_log'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), default='')
    ip = db.Column(db.String(50), default='')
    status = db.Column(db.SmallInteger, default=1)
    msg = db.Column(db.String(255), default='')
    login_time = db.Column(db.DateTime, default=datetime.now)
