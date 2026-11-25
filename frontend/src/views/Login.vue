<template>
  <div class="login-page">
    <div class="bg" :style="{backgroundImage:`url(${bgUrl})`}"></div>
    <div class="overlay"></div>

    <!-- 顶部品牌条 -->
    <div class="topbar">
      <div class="logo">
        <svg width="34" height="34" viewBox="0 0 24 24" fill="none">
          <path d="M12 2 L4 6 V12 C4 17 8 21 12 22 C16 21 20 17 20 12 V6 Z" stroke="#0fb8a3" stroke-width="1.6"/>
          <path d="M9 12 L11 14 L15 10" stroke="#0fb8a3" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>
        <span>癌症数据分析与可视化系统</span>
      </div>
      <div class="meta">基于大数据的医学统计平台 · v1.0</div>
    </div>

    <!-- 登录卡片 -->
    <div class="login-card">
      <div class="card-head">
        <h2>欢迎登录</h2>
        <p>请使用账号密码进入系统</p>
      </div>

      <el-form :model="form" :rules="rules" ref="formRef" size="large" @keyup.enter="onSubmit">
        <el-form-item prop="username">
          <el-input v-model="form.username" placeholder="请输入账号" :prefix-icon="User" />
        </el-form-item>
        <el-form-item prop="password">
          <el-input v-model="form.password" type="password" show-password placeholder="请输入密码" :prefix-icon="Lock" />
        </el-form-item>
        <el-form-item>
          <div class="row-between">
            <el-checkbox v-model="remember">记住我</el-checkbox>
            <a class="link" @click="$message.info('请联系系统管理员重置')">忘记密码?</a>
          </div>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" class="submit-btn" :loading="loading" @click="onSubmit">登 录</el-button>
        </el-form-item>
        <div class="bottom-row">
          还没有账号？<router-link to="/register" class="link">立即注册</router-link>
        </div>
      </el-form>

      <div class="hint">默认账号 <code>admin</code> / <code>123456</code></div>
    </div>

    <div class="footer-tip">© 2026 Cancer Data Analytics Platform · 仅供学术研究使用</div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { User, Lock } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import { useUserStore } from '@/store/user'

const bgUrl = '/login-bg.svg'
const router = useRouter()
const us = useUserStore()
const formRef = ref()
const loading = ref(false)
const remember = ref(true)
const form = reactive({ username: 'admin', password: '123456' })
const rules = {
  username: [{ required: true, message: '请输入账号', trigger: 'blur' }],
  password: [{ required: true, message: '请输入密码', trigger: 'blur' }]
}
async function onSubmit() {
  await formRef.value.validate()
  loading.value = true
  try {
    await us.login(form)
    ElMessage.success('登录成功')
    router.push('/dashboard')
  } catch (e) {
    // 全局拦截器已经提示
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-page {
  position: fixed; inset: 0;
  overflow: hidden;
  font-family: 'Helvetica Neue', 'PingFang SC', 'Microsoft YaHei', sans-serif;
}
.bg {
  position: absolute; inset: 0;
  background-size: cover; background-position: center;
  filter: saturate(1.05);
}
.overlay {
  position: absolute; inset: 0;
  background:
    radial-gradient(circle at 80% 50%, rgba(15, 184, 163, 0.08), transparent 50%),
    linear-gradient(135deg, rgba(8, 26, 56, 0.05) 0%, rgba(10, 32, 70, 0.35) 100%);
  pointer-events: none;
}
.topbar {
  position: absolute; left: 0; right: 0; top: 0;
  padding: 22px 48px;
  display: flex; justify-content: space-between; align-items: center;
  color: #fff;
  z-index: 10;
}
.logo { display: flex; align-items: center; gap: 12px; font-size: 18px; font-weight: 600; letter-spacing: 1px; }
.logo span { text-shadow: 0 1px 4px rgba(0,0,0,0.4); }
.meta { font-size: 13px; color: rgba(255,255,255,0.7); }

.login-card {
  position: absolute;
  top: 50%; right: 8vw;
  transform: translateY(-50%);
  width: 400px;
  background: rgba(255,255,255,0.96);
  backdrop-filter: blur(12px);
  border-radius: 14px;
  padding: 38px 40px 28px;
  box-shadow: 0 20px 60px rgba(0,0,0,0.35), 0 0 0 1px rgba(255,255,255,0.1) inset;
}
.card-head { margin-bottom: 24px; }
.card-head h2 { margin: 0 0 6px; font-size: 24px; font-weight: 700; color: #1f2d3d; letter-spacing: 1px; }
.card-head p { margin: 0; color: #8492a6; font-size: 13px; }

.row-between { width: 100%; display: flex; justify-content: space-between; align-items: center; }
.link { color: #1e63b8; cursor: pointer; font-size: 13px; text-decoration: none; }
.link:hover { color: #0fb8a3; }

.submit-btn {
  width: 100%;
  height: 44px;
  font-size: 15px;
  letter-spacing: 4px;
  background: linear-gradient(90deg, #1e63b8 0%, #0fb8a3 100%);
  border: none;
  border-radius: 6px;
}
.submit-btn:hover { background: linear-gradient(90deg, #2a72c7 0%, #16cab3 100%); }

.bottom-row { text-align: center; color: #8492a6; font-size: 13px; }
.hint {
  margin-top: 18px;
  text-align: center;
  font-size: 12px;
  color: #8492a6;
}
.hint code {
  background: #f0f3f8;
  color: #1e63b8;
  padding: 1px 6px;
  border-radius: 3px;
  font-family: Consolas, monospace;
}

.footer-tip {
  position: absolute; bottom: 16px; left: 0; right: 0;
  text-align: center;
  color: rgba(255,255,255,0.55);
  font-size: 12px;
  letter-spacing: 1px;
}

:deep(.el-input__wrapper) { padding: 4px 12px; box-shadow: 0 0 0 1px #dde3ec inset; }
:deep(.el-input__wrapper.is-focus) { box-shadow: 0 0 0 1px #1e63b8 inset; }

@media (max-width: 900px) {
  .login-card { right: 50%; transform: translate(50%, -50%); width: calc(100vw - 40px); max-width: 380px; }
  .topbar .meta { display: none; }
}
</style>
