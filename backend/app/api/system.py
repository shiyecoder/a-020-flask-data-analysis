"""系统管理：用户、角色、菜单"""
from flask import Blueprint, request
from sqlalchemy import or_
from app.models import db, SysUser, SysRole, SysMenu, SysRoleMenu
from app.utils.common import success, error, page_result, login_required, encrypt_password

system_bp = Blueprint('system', __name__)


# ============ 用户管理 ============
@system_bp.route('/user/page', methods=['GET'])
@login_required
def user_page():
    """用户分页列表"""
    current = int(request.args.get('current', 1))
    size = int(request.args.get('size', 10))
    keyword = request.args.get('keyword', '').strip()
    status = request.args.get('status', '')
    q = SysUser.query
    if keyword:
        q = q.filter(or_(SysUser.username.like(f'%{keyword}%'),
                         SysUser.nickname.like(f'%{keyword}%')))
    if status != '':
        q = q.filter(SysUser.status == int(status))
    total = q.count()
    items = q.order_by(SysUser.id.desc()).offset((current - 1) * size).limit(size).all()
    # 附加角色名
    roles = {r.id: r.role_name for r in SysRole.query.all()}
    records = []
    for u in items:
        d = u.to_dict()
        d['roleName'] = roles.get(u.role_id, '')
        records.append(d)
    return page_result(records, total, current, size)


@system_bp.route('/user', methods=['POST'])
@login_required
def user_add():
    data = request.get_json() or {}
    if SysUser.query.filter_by(username=data.get('username', '')).first():
        return error('用户名已存在', 400)
    user = SysUser(
        username=data.get('username'),
        password=encrypt_password(data.get('password', '123456')),
        nickname=data.get('nickname', ''),
        email=data.get('email', ''),
        phone=data.get('phone', ''),
        sex=int(data.get('sex', 0)),
        status=int(data.get('status', 1)),
        role_id=int(data.get('roleId', 3))
    )
    db.session.add(user)
    db.session.commit()
    return success(msg='添加成功')


@system_bp.route('/user/<int:uid>', methods=['PUT'])
@login_required
def user_update(uid):
    user = SysUser.query.get(uid)
    if not user:
        return error('用户不存在', 404)
    data = request.get_json() or {}
    for k in ['nickname', 'email', 'phone', 'avatar']:
        if k in data:
            setattr(user, k, data[k])
    if 'sex' in data: user.sex = int(data['sex'])
    if 'status' in data: user.status = int(data['status'])
    if 'roleId' in data: user.role_id = int(data['roleId'])
    db.session.commit()
    return success(msg='更新成功')


@system_bp.route('/user/<int:uid>', methods=['DELETE'])
@login_required
def user_delete(uid):
    user = SysUser.query.get(uid)
    if not user:
        return error('用户不存在', 404)
    if user.username == 'admin':
        return error('不能删除超级管理员', 400)
    db.session.delete(user)
    db.session.commit()
    return success(msg='删除成功')


@system_bp.route('/user/<int:uid>/reset', methods=['PUT'])
@login_required
def user_reset(uid):
    user = SysUser.query.get(uid)
    if not user:
        return error('用户不存在', 404)
    user.password = encrypt_password('123456')
    db.session.commit()
    return success(msg='密码已重置为 123456')


# ============ 角色管理 ============
@system_bp.route('/role/page', methods=['GET'])
@login_required
def role_page():
    current = int(request.args.get('current', 1))
    size = int(request.args.get('size', 10))
    keyword = request.args.get('keyword', '').strip()
    q = SysRole.query
    if keyword:
        q = q.filter(SysRole.role_name.like(f'%{keyword}%'))
    total = q.count()
    items = q.order_by(SysRole.id.asc()).offset((current - 1) * size).limit(size).all()
    return page_result([r.to_dict() for r in items], total, current, size)


@system_bp.route('/role/list', methods=['GET'])
@login_required
def role_list():
    """所有角色（用于下拉）"""
    return success([r.to_dict() for r in SysRole.query.order_by(SysRole.id).all()])


@system_bp.route('/role', methods=['POST'])
@login_required
def role_add():
    data = request.get_json() or {}
    if SysRole.query.filter_by(role_code=data.get('roleCode', '')).first():
        return error('角色编码已存在', 400)
    role = SysRole(role_name=data.get('roleName'), role_code=data.get('roleCode'),
                   description=data.get('description', ''), status=int(data.get('status', 1)))
    db.session.add(role)
    db.session.commit()
    return success(msg='添加成功')


@system_bp.route('/role/<int:rid>', methods=['PUT'])
@login_required
def role_update(rid):
    role = SysRole.query.get(rid)
    if not role:
        return error('角色不存在', 404)
    data = request.get_json() or {}
    role.role_name = data.get('roleName', role.role_name)
    role.description = data.get('description', role.description)
    if 'status' in data: role.status = int(data['status'])
    db.session.commit()
    return success(msg='更新成功')


@system_bp.route('/role/<int:rid>', methods=['DELETE'])
@login_required
def role_delete(rid):
    role = SysRole.query.get(rid)
    if not role:
        return error('角色不存在', 404)
    if role.role_code == 'admin':
        return error('不能删除管理员角色', 400)
    SysRoleMenu.query.filter_by(role_id=rid).delete()
    db.session.delete(role)
    db.session.commit()
    return success(msg='删除成功')


@system_bp.route('/role/<int:rid>/menus', methods=['GET'])
@login_required
def role_get_menus(rid):
    """获取角色已分配的菜单ID"""
    ids = [r.menu_id for r in SysRoleMenu.query.filter_by(role_id=rid).all()]
    return success(ids)


@system_bp.route('/role/<int:rid>/menus', methods=['PUT'])
@login_required
def role_assign_menus(rid):
    """为角色分配菜单"""
    data = request.get_json() or {}
    menu_ids = data.get('menuIds', [])
    SysRoleMenu.query.filter_by(role_id=rid).delete()
    for mid in menu_ids:
        db.session.add(SysRoleMenu(role_id=rid, menu_id=mid))
    db.session.commit()
    return success(msg='分配成功')


# ============ 菜单管理 ============
@system_bp.route('/menu/tree', methods=['GET'])
@login_required
def menu_tree():
    """所有菜单（树形）— 不过滤 visible，便于角色分配"""
    menus = SysMenu.query.order_by(SysMenu.sort_order).all()
    items = [m.to_dict() for m in menus]

    def build(parent_id):
        nodes = []
        for m in items:
            if m['parentId'] == parent_id:
                children = build(m['id'])
                if children:
                    m['children'] = children
                nodes.append(m)
        return nodes
    return success(build(0))


@system_bp.route('/menu/tree-assign', methods=['GET'])
@login_required
def menu_tree_assign():
    """用于角色分配：隐藏菜单管理项"""
    menus = SysMenu.query.filter(SysMenu.menu_code != 'system:menu').order_by(SysMenu.sort_order).all()
    items = [m.to_dict() for m in menus]

    def build(parent_id):
        nodes = []
        for m in items:
            if m['parentId'] == parent_id:
                children = build(m['id'])
                if children:
                    m['children'] = children
                nodes.append(m)
        return nodes
    return success(build(0))


@system_bp.route('/menu', methods=['POST'])
@login_required
def menu_add():
    data = request.get_json() or {}
    menu = SysMenu(
        parent_id=int(data.get('parentId', 0)),
        menu_name=data.get('menuName'),
        menu_code=data.get('menuCode', ''),
        menu_type=int(data.get('menuType', 2)),
        path=data.get('path', ''),
        component=data.get('component', ''),
        icon=data.get('icon', ''),
        sort_order=int(data.get('sortOrder', 0)),
        visible=int(data.get('visible', 1)),
        status=int(data.get('status', 1))
    )
    db.session.add(menu)
    db.session.commit()
    return success(msg='添加成功')


@system_bp.route('/menu/<int:mid>', methods=['PUT'])
@login_required
def menu_update(mid):
    menu = SysMenu.query.get(mid)
    if not menu:
        return error('菜单不存在', 404)
    data = request.get_json() or {}
    for k_in, k_db in [('menuName','menu_name'),('menuCode','menu_code'),('path','path'),
                       ('component','component'),('icon','icon')]:
        if k_in in data: setattr(menu, k_db, data[k_in])
    for k_in, k_db in [('parentId','parent_id'),('menuType','menu_type'),('sortOrder','sort_order'),
                       ('visible','visible'),('status','status')]:
        if k_in in data: setattr(menu, k_db, int(data[k_in]))
    db.session.commit()
    return success(msg='更新成功')


@system_bp.route('/menu/<int:mid>', methods=['DELETE'])
@login_required
def menu_delete(mid):
    if SysMenu.query.filter_by(parent_id=mid).first():
        return error('请先删除子菜单', 400)
    menu = SysMenu.query.get(mid)
    if menu:
        SysRoleMenu.query.filter_by(menu_id=mid).delete()
        db.session.delete(menu)
        db.session.commit()
    return success(msg='删除成功')
