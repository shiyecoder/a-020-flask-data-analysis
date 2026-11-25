"""项目配置文件"""
import os

class Config:
    # ===== 数据库配置 =====
    DB_HOST = 'localhost'
    DB_PORT = 3306
    DB_USER = 'root'
    DB_PASSWORD = '123456'
    DB_NAME = 'cancer_analysis_db'
    SQLALCHEMY_DATABASE_URI = f'mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {'pool_pre_ping': True, 'pool_recycle': 3600}

    # ===== JWT 配置 =====
    JWT_SECRET = 'cancer_analysis_secret_key_2025'
    JWT_EXPIRE_HOURS = 24

    # ===== 密码加密盐 =====
    PASSWORD_SALT = 'cancer_salt'

    # ===== 文件上传 =====
    UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'uploads')
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'}
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB

    # ===== 服务端口 =====
    PORT = 8081
