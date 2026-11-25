"""认证相关：登录、注册、获取用户信息、菜单"""
from flask import Blueprint, request, g
from app.models import db, SysUser, SysRole, SysMenu, SysRoleMenu, SysLoginLog
from app.utils.common import success, error, encrypt_password, verify_password, generate_token, login_required

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/login', methods=['POST'])
def login():
    """用户登录"""
    data = request.get_json() or {}
    username = data.get('username', '').strip()
    password = data.get('password', '')
    if not username or not password:
        return error('用户名和密码不能为空', 400)
    user = SysUser.query.filter_by(username=username).first()
    if not user or not verify_password(password, user.password):
        # 记录失败日志
        db.session.add(SysLoginLog(username=username, ip=request.remote_addr,
                                    status=0, msg='账号或密码错误'))
        db.session.commit()
        return error('账号或密码错误', 400)
    if user.status == 0:
        return error('账号已被禁用', 400)
    token = generate_token(user.id, user.username, user.role_id)
    db.session.add(SysLoginLog(username=username, ip=request.remote_addr, status=1, msg='登录成功'))
    db.session.commit()
    return success({'token': token, 'userInfo': user.to_dict()}, '登录成功')


@auth_bp.route('/register', methods=['POST'])
def register():
    """用户注册（默认普通用户角色 role_id=3）"""
    data = request.get_json() or {}
    username = data.get('username', '').strip()
    password = data.get('password', '')
    nickname = data.get('nickname', '') or username
    if not username or not password:
        return error('用户名和密码不能为空', 400)
    if len(password) < 6:
        return error('密码长度不能小于6位', 400)
    if SysUser.query.filter_by(username=username).first():
        return error('用户名已存在', 400)
    user = SysUser(username=username, password=encrypt_password(password),
                   nickname=nickname, role_id=3, status=1)
    db.session.add(user)
    db.session.commit()
    return success(msg='注册成功')


@auth_bp.route('/info', methods=['GET'])
@login_required
def get_info():
    """获取当前登录用户信息"""
    user = SysUser.query.get(g.current_user['user_id'])
    if not user:
        return error('用户不存在', 404)
    role = SysRole.query.get(user.role_id)
    info = user.to_dict()
    info['roleName'] = role.role_name if role else ''
    info['roleCode'] = role.role_code if role else ''
    return success(info)


@auth_bp.route('/menus', methods=['GET'])
@login_required
def get_menus():
    """根据当前用户角色动态获取菜单（树形结构）"""
    role_id = g.current_user['role_id']
    # 查询该角色拥有的菜单ID
    menu_ids = [r.menu_id for r in SysRoleMenu.query.filter_by(role_id=role_id).all()]
    # 查询可见、启用的菜单
    menus = SysMenu.query.filter(SysMenu.id.in_(menu_ids), SysMenu.status == 1,
                                  SysMenu.visible == 1).order_by(SysMenu.sort_order).all()
    menu_list = [m.to_dict() for m in menus]
    # 构建树
    tree = build_menu_tree(menu_list, 0)
    return success(tree)


def build_menu_tree(menus, parent_id):
    tree = []
    for m in menus:
        if m['parentId'] == parent_id:
            children = build_menu_tree(menus, m['id'])
            if children:
                m['children'] = children
            tree.append(m)
    return tree


@auth_bp.route('/logout', methods=['POST'])
@login_required
def logout():
    return success(msg='退出成功')


@auth_bp.route('/password', methods=['PUT'])
@login_required
def change_password():
    """修改密码"""
    data = request.get_json() or {}
    old_pwd = data.get('oldPassword', '')
    new_pwd = data.get('newPassword', '')
    if not new_pwd or len(new_pwd) < 6:
        return error('新密码不能少于6位', 400)
    user = SysUser.query.get(g.current_user['user_id'])
    if not verify_password(old_pwd, user.password):
        return error('原密码错误', 400)
    user.password = encrypt_password(new_pwd)
    db.session.commit()
    return success(msg='密码修改成功')


@auth_bp.route('/profile', methods=['PUT'])
@login_required
def update_profile():
    """更新个人信息"""
    data = request.get_json() or {}
    user = SysUser.query.get(g.current_user['user_id'])
    if not user:
        return error('用户不存在', 404)
    for k in ['nickname', 'email', 'phone']:
        if k in data:
            setattr(user, k, data[k])
    if 'sex' in data:
        user.sex = int(data['sex'])
    if 'avatar' in data:
        user.avatar = data['avatar']
    db.session.commit()
    return success(user.to_dict(), '更新成功')
