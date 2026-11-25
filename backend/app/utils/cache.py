"""简单内存缓存：数据导入后基本不变，按 TTL 缓存结果以提升大屏/分析接口响应速度"""
import time
from functools import wraps
from threading import Lock

_store = {}
_lock = Lock()


def cached(ttl: int = 600):
    """按函数名+参数缓存返回值，默认 10 分钟"""
    def deco(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            key = f'{fn.__module__}.{fn.__name__}:{args}:{sorted(kwargs.items())}'
            now = time.time()
            with _lock:
                hit = _store.get(key)
                if hit and hit[0] > now:
                    return hit[1]
            result = fn(*args, **kwargs)
            with _lock:
                _store[key] = (now + ttl, result)
            return result
        return wrapper
    return deco


def clear_cache():
    with _lock:
        _store.clear()
