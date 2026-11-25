"""通用工具：响应封装、密码、JWT、装饰器"""
import hashlib
import time
import jwt
from functools import wraps
from datetime import datetime, timedelta
from flask import jsonify, request, g
from config import Config


# ========== 统一响应 ==========
def success(data=None, msg='操作成功'):
    return jsonify({'code': 200, 'msg': msg, 'data': data})


def error(msg='操作失败', code=500, data=None):
    return jsonify({'code': code, 'msg': msg, 'data': data})


def page_result(records, total, current=1, size=10):
    """分页结果封装"""
    return success({
        'records': records,
        'total': total,
        'current': current,
        'size': size
    })


# ========== 密码加密 ==========
def encrypt_password(password: str) -> str:
    """MD5 + 盐"""
    return hashlib.md5((password + Config.PASSWORD_SALT).encode('utf-8')).hexdigest()


def verify_password(raw: str, hashed: str) -> bool:
    return encrypt_password(raw) == hashed


# ========== JWT ==========
def generate_token(user_id: int, username: str, role_id: int) -> str:
    """生成JWT Token"""
    payload = {
        'user_id': user_id,
        'username': username,
        'role_id': role_id,
        'exp': datetime.utcnow() + timedelta(hours=Config.JWT_EXPIRE_HOURS),
        'iat': datetime.utcnow()
    }
    return jwt.encode(payload, Config.JWT_SECRET, algorithm='HS256')


def decode_token(token: str):
    """解析Token，失败返回None"""
    try:
        return jwt.decode(token, Config.JWT_SECRET, algorithms=['HS256'])
    except Exception:
        return None


# ========== 装饰器：登录校验 ==========
def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        token = request.headers.get('Authorization', '')
        if token.startswith('Bearer '):
            token = token[7:]
        payload = decode_token(token)
        if not payload:
            return error('登录已失效，请重新登录', 401)
        g.current_user = payload
        return f(*args, **kwargs)
    return wrapper


# ========== 时间格式化 ==========
def fmt_time(dt):
    """全局时间格式化函数"""
    if dt is None:
        return ''
    if isinstance(dt, datetime):
        return dt.strftime('%Y-%m-%d %H:%M:%S')
    return str(dt)
