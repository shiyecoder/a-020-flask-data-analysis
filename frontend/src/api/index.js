// API 接口集合
import req from '@/utils/request'

// 认证
export const apiLogin    = (data) => req.post('/auth/login', data)
export const apiRegister = (data) => req.post('/auth/register', data)
export const apiInfo     = ()     => req.get('/auth/info')
export const apiMenus    = ()     => req.get('/auth/menus')
export const apiLogout   = ()     => req.post('/auth/logout')
export const apiChangePwd= (data) => req.put('/auth/password', data)
export const apiUpdateProfile = (data) => req.put('/auth/profile', data)

// 用户
export const apiUserPage = (params) => req.get('/system/user/page', { params })
export const apiUserAdd  = (data) => req.post('/system/user', data)
export const apiUserUpdate = (id, data) => req.put(`/system/user/${id}`, data)
export const apiUserDelete = (id) => req.delete(`/system/user/${id}`)
export const apiUserReset  = (id) => req.put(`/system/user/${id}/reset`)

// 角色
export const apiRolePage = (params) => req.get('/system/role/page', { params })
export const apiRoleList = ()       => req.get('/system/role/list')
export const apiRoleAdd  = (data) => req.post('/system/role', data)
export const apiRoleUpdate=(id,data)=>req.put(`/system/role/${id}`, data)
export const apiRoleDelete=(id) => req.delete(`/system/role/${id}`)
export const apiRoleMenus =(id) => req.get(`/system/role/${id}/menus`)
export const apiRoleAssign=(id,data)=>req.put(`/system/role/${id}/menus`, data)

// 菜单
export const apiMenuTree   = () => req.get('/system/menu/tree')
export const apiMenuTreeAssign = () => req.get('/system/menu/tree-assign')
export const apiMenuAdd    = (data) => req.post('/system/menu', data)
export const apiMenuUpdate = (id, data) => req.put(`/system/menu/${id}`, data)
export const apiMenuDelete = (id) => req.delete(`/system/menu/${id}`)

// 患者
export const apiPatientPage = (params) => req.get('/patient/page', { params })
export const apiPatientDetail = (id) => req.get(`/patient/${id}`)
export const apiPatientAdd  = (data) => req.post('/patient', data)
export const apiPatientUpdate = (id, data) => req.put(`/patient/${id}`, data)
export const apiPatientDelete = (id) => req.delete(`/patient/${id}`)
export const apiPatientOptions = () => req.get('/patient/options')

// 公告
export const apiNoticePage = (params) => req.get('/notice/page', { params })
export const apiNoticeDetail = (id) => req.get(`/notice/${id}`)
export const apiNoticeAdd  = (data) => req.post('/notice', data)
export const apiNoticeUpdate = (id, data) => req.put(`/notice/${id}`, data)
export const apiNoticeDelete = (id) => req.delete(`/notice/${id}`)

// 分析
export const apiDashboard = () => req.get('/analysis/dashboard')
export const apiSurvival  = () => req.get('/analysis/survival')
export const apiTreatment = () => req.get('/analysis/treatment')
export const apiStage     = () => req.get('/analysis/stage')
export const apiHistology = () => req.get('/analysis/histology')

// 数据大屏
export const apiScreenOverview  = () => req.get('/analysis/screen/overview')
export const apiScreenSurvival  = () => req.get('/analysis/screen/survival')
export const apiScreenTreatment = () => req.get('/analysis/screen/treatment')
