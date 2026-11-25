<template>
  <el-container class="layout">
    <!-- 侧边栏 -->
    <el-aside width="220px" class="sidebar">
      <div class="logo">
        <el-icon style="font-size:22px;"><FirstAidKit /></el-icon>
        <span>癌症数据分析系统</span>
      </div>
      <el-menu :default-active="activeMenu" background-color="transparent" @select="onSelect"
               text-color="#cfd8e3" active-text-color="#fff" :unique-opened="true">
        <template v-for="m in menus" :key="m.id">
          <el-sub-menu v-if="m.children && m.children.length" :index="String(m.id)">
            <template #title>
              <el-icon><component :is="m.icon || 'Menu'" /></el-icon>
              <span>{{ m.menuName }}</span>
            </template>
            <el-menu-item v-for="c in m.children" :key="c.id" :index="c.path">
              <el-icon><component :is="c.icon || 'Menu'" /></el-icon>
              <span>{{ c.menuName }}</span>
            </el-menu-item>
          </el-sub-menu>
          <el-menu-item v-else :index="m.path">
            <el-icon><component :is="m.icon || 'Menu'" /></el-icon>
            <span>{{ m.menuName }}</span>
          </el-menu-item>
        </template>
      </el-menu>
    </el-aside>

    <el-container>
      <!-- 顶部导航栏 -->
      <el-header class="header">
        <div class="bread">
          <el-icon><Location /></el-icon>
          <span>{{ $route.meta.title || '' }}</span>
        </div>
        <div class="userbar">
          <el-dropdown @command="handleCommand">
            <div class="user-info">
              <el-avatar :size="32" :src="avatarUrl">
                <el-icon><UserFilled /></el-icon>
              </el-avatar>
              <span class="nick">{{ userInfo?.nickname || userInfo?.username }}</span>
              <el-icon><CaretBottom /></el-icon>
            </div>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="profile">
                  <el-icon><User /></el-icon>个人中心
                </el-dropdown-item>
                <el-dropdown-item command="logout" divided>
                  <el-icon><SwitchButton /></el-icon>退出登录
                </el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </el-header>

      <!-- 内容区 -->
      <el-main class="main">
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/store/user'
import { ElMessageBox } from 'element-plus'

const router = useRouter()
const us = useUserStore()
const menus = ref([])

const userInfo = computed(() => us.userInfo)
const avatarUrl = computed(() => us.userInfo?.avatar || '')
const activeMenu = computed(() => router.currentRoute.value.path)

onMounted(async () => {
  try {
    await us.fetchUserInfo()
    menus.value = await us.fetchMenus()
  } catch (e) { /* 拦截器已处理 */ }
})

function onSelect(idx) {
  if (!idx) return
  if (idx.startsWith('/screen/')) {
    window.open('/#' + idx, '_blank')
  } else {
    router.push(idx)
  }
}

function handleCommand(cmd) {
  if (cmd === 'profile') router.push('/profile')
  else if (cmd === 'logout') {
    ElMessageBox.confirm('确认退出登录？', '提示', { type: 'warning' })
      .then(() => { us.logout(); router.push('/login') })
      .catch(() => {})
  }
}
</script>

<style scoped>
.layout { height: 100vh; }
.sidebar {
  background: linear-gradient(180deg, #1a3760 0%, #0f2548 100%);
  overflow-y: auto;
}
.logo {
  height: 60px; display:flex; align-items:center; justify-content:center;
  color: #fff; font-size: 16px; font-weight: 600;
  gap: 8px; border-bottom: 1px solid rgba(255,255,255,0.08);
  background: rgba(255,255,255,0.04);
}
:deep(.el-menu) { border-right: none; }
:deep(.el-menu-item.is-active) {
  background: linear-gradient(90deg, rgba(30,99,184,0.4), transparent) !important;
  border-left: 3px solid var(--primary-light);
}
:deep(.el-menu-item:hover), :deep(.el-sub-menu__title:hover) {
  background-color: rgba(255,255,255,0.06) !important;
  color: #fff !important;
}
.header {
  background: #fff; display:flex; justify-content: space-between; align-items: center;
  padding: 0 24px; border-bottom: 1px solid var(--border);
  box-shadow: 0 1px 4px rgba(31,45,61,0.04);
}
.bread { display: flex; align-items: center; gap: 6px; color: var(--text-regular); font-size: 15px; }
.userbar { display: flex; align-items: center; gap: 12px; }
.user-info {
  display: flex; align-items: center; gap: 8px; cursor: pointer; padding: 4px 8px;
  border-radius: 6px;
}
.user-info:hover { background: var(--bg-base); }
.nick { font-size: 14px; color: var(--text-primary); }
.main { padding: 0; background: var(--bg-base); }
</style>
