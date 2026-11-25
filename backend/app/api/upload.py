"""文件上传"""
import os
import uuid
from datetime import datetime
from flask import Blueprint, request, send_from_directory
from werkzeug.utils import secure_filename
from app.utils.common import success, error, login_required
from config import Config

upload_bp = Blueprint('upload', __name__)


def allowed(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in Config.ALLOWED_EXTENSIONS


@upload_bp.route('/upload', methods=['POST'])
@login_required
def upload_file():
    """图片上传，保存到 D:/项目同名目录/uploads/yyyyMM"""
    if 'file' not in request.files:
        return error('未上传文件', 400)
    file = request.files['file']
    if not file or file.filename == '':
        return error('文件名为空', 400)
    if not allowed(file.filename):
        return error('不支持的文件类型', 400)
    # 按月份归档
    sub = datetime.now().strftime('%Y%m')
    folder = os.path.join(Config.UPLOAD_FOLDER, sub)
    os.makedirs(folder, exist_ok=True)
    ext = file.filename.rsplit('.', 1)[1].lower()
    fname = f"{uuid.uuid4().hex}.{ext}"
    full_path = os.path.join(folder, fname)
    file.save(full_path)
    # 返回访问 URL
    rel_url = f"/api/files/{sub}/{fname}"
    return success({'url': rel_url, 'name': file.filename}, '上传成功')


@upload_bp.route('/files/<sub>/<fname>', methods=['GET'])
def serve_file(sub, fname):
    """提供文件访问"""
    folder = os.path.join(Config.UPLOAD_FOLDER, sub)
    return send_from_directory(folder, fname)
