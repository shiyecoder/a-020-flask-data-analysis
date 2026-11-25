// 路由配置
import { createRouter, createWebHashHistory } from 'vue-router'

const routes = [
  { path: '/login', name: 'Login', component: () => import('@/views/Login.vue'), meta: { public: true } },
  { path: '/register', name: 'Register', component: () => import('@/views/Register.vue'), meta: { public: true } },
  { path: '/screen/overview', name: 'ScreenOverview', component: () => import('@/views/screen/Overview.vue'), meta: { title: '综合数据大屏', fullscreen: true } },
  { path: '/screen/survival', name: 'ScreenSurvival', component: () => import('@/views/screen/Survival.vue'), meta: { title: '生存大屏', fullscreen: true } },
  { path: '/screen/treatment', name: 'ScreenTreatment', component: () => import('@/views/screen/Treatment.vue'), meta: { title: '诊疗大屏', fullscreen: true } },
  {
    path: '/',
    component: () => import('@/layout/Layout.vue'),
    redirect: '/dashboard',
    children: [
      { path: 'dashboard', name: 'Dashboard', component: () => import('@/views/Dashboard.vue'), meta: { title: '数据看板' } },
      { path: 'patient/list', name: 'PatientList', component: () => import('@/views/patient/List.vue'), meta: { title: '患者列表' } },
      { path: 'patient/import', name: 'PatientImport', component: () => import('@/views/patient/Import.vue'), meta: { title: '数据导入' } },
      { path: 'analysis/survival', name: 'Survival', component: () => import('@/views/analysis/Survival.vue'), meta: { title: '生存分析' } },
      { path: 'analysis/treatment', name: 'Treatment', component: () => import('@/views/analysis/Treatment.vue'), meta: { title: '治疗分析' } },
      { path: 'analysis/stage', name: 'Stage', component: () => import('@/views/analysis/Stage.vue'), meta: { title: '分期分布' } },
      { path: 'analysis/histology', name: 'Histology', component: () => import('@/views/analysis/Histology.vue'), meta: { title: '组织学分级' } },
      { path: 'notice', name: 'Notice', component: () => import('@/views/notice/List.vue'), meta: { title: '公告管理' } },
      { path: 'system/user', name: 'SysUser', component: () => import('@/views/system/User.vue'), meta: { title: '用户管理' } },
      { path: 'system/role', name: 'SysRole', component: () => import('@/views/system/Role.vue'), meta: { title: '角色管理' } },
      { path: 'system/menu', name: 'SysMenu', component: () => import('@/views/system/Menu.vue'), meta: { title: '菜单管理' } },
      { path: 'profile', name: 'Profile', component: () => import('@/views/Profile.vue'), meta: { title: '个人中心' } }
    ]
  },
  { path: '/:pathMatch(.*)*', redirect: '/dashboard' }
]

const router = createRouter({
  history: createWebHashHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  if (to.meta.public) return next()
  if (!token) return next('/login')
  next()
})

export default router
