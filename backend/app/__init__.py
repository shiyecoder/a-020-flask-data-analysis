"""Flask 应用工厂"""
from flask import Flask
from flask_cors import CORS
from config import Config
from app.models import db
from app.api.auth import auth_bp
from app.api.system import system_bp
from app.api.data import data_bp
from app.api.analysis import analysis_bp
from app.api.upload import upload_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    # 中文不转义
    app.config['JSON_AS_ASCII'] = False
    CORS(app, supports_credentials=True)
    db.init_app(app)

    # 注册蓝图（统一前缀 /api）
    app.register_blueprint(auth_bp,     url_prefix='/api/auth')
    app.register_blueprint(system_bp,   url_prefix='/api/system')
    app.register_blueprint(data_bp,     url_prefix='/api')
    app.register_blueprint(analysis_bp, url_prefix='/api/analysis')
    app.register_blueprint(upload_bp,   url_prefix='/api')

    @app.route('/')
    def index():
        return {'msg': '癌症数据分析系统 API', 'version': '1.0'}

    # 启动时检测数据并自动导入
    with app.app_context():
        try:
            from app.models import CancerPatient
            count = db.session.query(CancerPatient).count()
            if count == 0:
                print('[启动检测] cancer_patient 表为空，开始自动导入数据...')
                import threading, subprocess, os, sys
                def run_import():
                    backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
                    script = os.path.join(backend_dir, 'import_data.py')
                    print(f'[启动检测] 执行: {sys.executable} {script}')
                    subprocess.Popen([sys.executable, script], cwd=backend_dir)
                threading.Thread(target=run_import, daemon=True).start()
            else:
                print(f'[启动检测] cancer_patient 已有 {count} 条数据')
        except Exception as e:
            print(f'[启动检测] 数据检测失败: {e}')

    return app
