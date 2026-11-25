<template>
  <div class="user-home">
    <div class="welcome-banner">
      <div class="welcome-text">
        <h2>您好，{{ us.userInfo?.nickname || us.userInfo?.username }} 🌿</h2>
        <p>欢迎使用癌症数据分析平台 · 关注健康，从数据洞察开始</p>
      </div>
      <div class="welcome-deco">
        <el-icon :size="80" style="opacity:.2;color:#fff"><FirstAidKit /></el-icon>
      </div>
    </div>

    <div class="info-row">
      <el-card shadow="never" class="card">
        <template #header><span class="ct">📌 个人信息</span></template>
        <ul class="info-list">
          <li><span class="lbl">用户名</span><span class="val">{{ us.userInfo?.username }}</span></li>
          <li><span class="lbl">昵称</span><span class="val">{{ us.userInfo?.nickname || '-' }}</span></li>
          <li><span class="lbl">邮箱</span><span class="val">{{ us.userInfo?.email || '-' }}</span></li>
          <li><span class="lbl">手机</span><span class="val">{{ us.userInfo?.phone || '-' }}</span></li>
          <li><span class="lbl">角色</span><span class="val">{{ roleName }}</span></li>
          <li><span class="lbl">最近登录</span><span class="val">{{ us.userInfo?.lastLoginTime || '首次登录' }}</span></li>
        </ul>
        <el-button type="primary" plain style="margin-top:12px;width:100%" @click="$router.push('/profile')">
          <el-icon><User /></el-icon> 修改个人信息
        </el-button>
      </el-card>

      <el-card shadow="never" class="card">
        <template #header><span class="ct">📢 系统公告</span></template>
        <div v-if="!notices.length" class="empty">暂无公告</div>
        <ul v-else class="notice-list">
          <li v-for="n in notices" :key="n.id" @click="$router.push('/notice')">
            <div class="dot"></div>
            <div class="nt">
              <div class="nt-title">{{ n.title }}</div>
              <div class="nt-time">{{ n.createTime?.slice(0,10) }}</div>
            </div>
            <el-icon class="arr"><ArrowRight /></el-icon>
          </li>
        </ul>
        <el-button type="primary" plain style="margin-top:12px;width:100%" @click="$router.push('/notice')">
          <el-icon><Bell /></el-icon> 查看全部公告
        </el-button>
      </el-card>
    </div>

    <el-card shadow="never" class="card">
      <template #header><span class="ct">📊 数据概览</span></template>
      <div class="overview">
        <div class="ov-item">
          <el-icon :size="32" color="#1e63b8"><User /></el-icon>
          <div class="ov-num">{{ cards.total?.toLocaleString() || 0 }}</div>
          <div class="ov-lbl">病例样本数</div>
        </div>
        <div class="ov-item">
          <el-icon :size="32" color="#14a866"><CircleCheck /></el-icon>
          <div class="ov-num">{{ cards.alive?.toLocaleString() || 0 }}</div>
          <div class="ov-lbl">存活人数</div>
        </div>
        <div class="ov-item">
          <el-icon :size="32" color="#0fb8a3"><PieChart /></el-icon>
          <div class="ov-num">{{ cards.sites || 0 }}</div>
          <div class="ov-lbl">原发部位种类</div>
        </div>
        <div class="ov-item">
          <el-icon :size="32" color="#d99a23"><Clock /></el-icon>
          <div class="ov-num">{{ cards.avgSurv || 0 }}</div>
          <div class="ov-lbl">平均生存月数</div>
        </div>
      </div>
    </el-card>

    <el-card shadow="never" class="card">
      <template #header><span class="ct">🔗 快速入口</span></template>
      <div class="quick">
        <div class="q-btn" @click="$router.push('/notice')">
          <el-icon :size="24"><Bell /></el-icon><span>查看公告</span>
        </div>
        <div class="q-btn" @click="$router.push('/profile')">
          <el-icon :size="24"><User /></el-icon><span>个人中心</span>
        </div>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { onMounted, ref, computed } from 'vue'
import { useUserStore } from '@/store/user'
import api from '@/utils/request'

const us = useUserStore()
const cards = ref({})
const notices = ref([])

const roleName = computed(()=>{
  const r = us.userInfo?.roleId
  return r === 1 ? '系统管理员' : r === 2 ? '科研人员' : '普通用户'
})

onMounted(async()=>{
  try {
    const r = await api.get('/analysis/screen/overview')
    cards.value = r.data.cards
  } catch(e){}
  try {
    const n = await api.get('/notice/page', { params: { current:1, size:5 } })
    notices.value = n.data.records || []
  } catch(e){}
})
</script>

<style scoped>
.user-home { padding:16px 20px; }
.welcome-banner {
  background: linear-gradient(135deg,#0fb8a3 0%,#14a866 100%);
  color:#fff;border-radius:10px;padding:24px 28px;margin-bottom:16px;
  display:flex;justify-content:space-between;align-items:center;
  box-shadow: 0 4px 16px rgba(15,184,163,0.3);
}
.welcome-text h2 { margin:0;font-size:22px; }
.welcome-text p { margin:8px 0 0;opacity:.9;font-size:13px; }
.info-row { display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-bottom:16px; }
.card { border-radius:8px;border:1px solid var(--border);margin-bottom:16px; }
.ct { font-size:14px;font-weight:600;color:var(--text-primary); }
.info-list { list-style:none;padding:0;margin:0; }
.info-list li { display:flex;justify-content:space-between;padding:10px 0;border-bottom:1px dashed var(--border); }
.info-list li:last-child { border-bottom:none; }
.lbl { color:var(--text-secondary);font-size:13px; }
.val { color:var(--text-primary);font-size:13px;font-weight:500; }
.empty { text-align:center;color:var(--text-secondary);padding:24px 0;font-size:13px; }
.notice-list { list-style:none;padding:0;margin:0; }
.notice-list li { display:flex;align-items:center;gap:10px;padding:10px 8px;border-radius:6px;cursor:pointer;transition:.2s; }
.notice-list li:hover { background:#f7faff; }
.notice-list .dot { width:6px;height:6px;border-radius:50%;background:var(--primary);flex-shrink:0; }
.nt { flex:1; }
.nt-title { font-size:13px;color:var(--text-primary);font-weight:500; }
.nt-time { font-size:11px;color:var(--text-secondary);margin-top:2px; }
.arr { color:var(--text-secondary); }
.overview { display:grid;grid-template-columns:repeat(4,1fr);gap:14px; }
.ov-item { text-align:center;padding:20px;background:#f7faff;border-radius:8px; }
.ov-num { font-size:28px;font-weight:700;margin-top:8px;color:var(--text-primary); }
.ov-lbl { font-size:12px;color:var(--text-secondary);margin-top:4px; }
.quick { display:grid;grid-template-columns:repeat(2,1fr);gap:14px; }
.q-btn { padding:24px;background:linear-gradient(135deg,rgba(30,99,184,0.05),rgba(15,184,163,0.05));
  border:1px dashed var(--border);border-radius:8px;text-align:center;cursor:pointer;transition:.2s;
  display:flex;flex-direction:column;align-items:center;gap:8px;color:var(--primary); }
.q-btn:hover { border-color:var(--primary);background:linear-gradient(135deg,rgba(30,99,184,0.1),rgba(15,184,163,0.1)); }
.q-btn span { font-size:14px;font-weight:500; }
</style>
