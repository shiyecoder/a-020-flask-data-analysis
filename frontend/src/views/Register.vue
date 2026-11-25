<template>
  <div class="login-page">
    <div class="bg" :style="{backgroundImage:`url(${bgUrl})`}"></div>
    <div class="overlay"></div>

    <div class="topbar">
      <div class="logo">
        <svg width="34" height="34" viewBox="0 0 24 24" fill="none">
          <path d="M12 2 L4 6 V12 C4 17 8 21 12 22 C16 21 20 17 20 12 V6 Z" stroke="#0fb8a3" stroke-width="1.6"/>
          <path d="M9 12 L11 14 L15 10" stroke="#0fb8a3" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>
        <span>癌症数据分析与可视化系统</span>
      </div>
      <div class="meta">注册即同意《数据使用与隐私规范》</div>
    </div>

    <div class="login-card register">
      <div class="card-head">
        <h2>账号注册</h2>
        <p>填写以下信息创建您的研究账号</p>
      </div>

      <el-form :model="form" :rules="rules" ref="formRef" size="large" @keyup.enter="onSubmit">
        <el-form-item prop="username">
          <el-input v-model="form.username" placeholder="账号(英文/数字, 4-20位)" :prefix-icon="User"/>
        </el-form-item>
        <el-form-item prop="nickname">
          <el-input v-model="form.nickname" placeholder="昵称(选填)" :prefix-icon="Avatar"/>
        </el-form-item>
        <el-form-item prop="password">
          <el-input v-model="form.password" type="password" show-password placeholder="密码(6位以上)" :prefix-icon="Lock"/>
        </el-form-item>
        <el-form-item prop="confirm">
          <el-input v-model="form.confirm" type="password" show-password placeholder="确认密码" :prefix-icon="Lock"/>
        </el-form-item>
        <el-form-item prop="email">
          <el-input v-model="form.email" placeholder="邮箱(选填)" :prefix-icon="Message"/>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" class="submit-btn" :loading="loading" @click="onSubmit">注 册</el-button>
        </el-form-item>
        <div class="bottom-row">
          已有账号？<router-link to="/login" class="link">返回登录</router-link>
        </div>
      </el-form>
    </div>

    <div class="footer-tip">© 2026 Cancer Data Analytics Platform · 仅供学术研究使用</div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { User, Lock, Message, Avatar } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import { apiRegister } from '@/api'

const bgUrl = '/login-bg.svg'
const router = useRouter()
const formRef = ref()
const loading = ref(false)
const form = reactive({ username:'', nickname:'', password:'', confirm:'', email:'' })

const validateConfirm = (rule, value, cb) => {
  if (value !== form.password) cb(new Error('两次密码不一致'))
  else cb()
}
const rules = {
  username: [
    { required: true, message: '请输入账号', trigger: 'blur' },
    { pattern: /^[A-Za-z0-9_]{4,20}$/, message: '4-20位英文/数字/下划线', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, message: '密码至少6位', trigger: 'blur' }
  ],
  confirm: [
    { required: true, message: '请再次输入密码', trigger: 'blur' },
    { validator: validateConfirm, trigger: 'blur' }
  ]
}
async function onSubmit() {
  await formRef.value.validate()
  loading.value = true
  try {
    await apiRegister({
      username: form.username,
      password: form.password,
      nickname: form.nickname,
      email: form.email
    })
    ElMessage.success('注册成功，请登录')
    router.push('/login')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-page { position: fixed; inset: 0; overflow: hidden; font-family: 'Helvetica Neue', 'PingFang SC', 'Microsoft YaHei', sans-serif; }
.bg { position: absolute; inset: 0; background-size: cover; background-position: center; }
.overlay {
  position: absolute; inset: 0;
  background: radial-gradient(circle at 80% 50%, rgba(15,184,163,0.08), transparent 50%),
              linear-gradient(135deg, rgba(8,26,56,0.05) 0%, rgba(10,32,70,0.35) 100%);
}
.topbar { position: absolute; left: 0; right: 0; top: 0; padding: 22px 48px; display: flex; justify-content: space-between; align-items: center; color: #fff; z-index: 10; }
.logo { display: flex; align-items: center; gap: 12px; font-size: 18px; font-weight: 600; letter-spacing: 1px; text-shadow: 0 1px 4px rgba(0,0,0,0.4); }
.meta { font-size: 13px; color: rgba(255,255,255,0.7); }

.login-card.register {
  position: absolute; top: 50%; right: 8vw; transform: translateY(-50%);
  width: 420px;
  background: rgba(255,255,255,0.96);
  backdrop-filter: blur(12px);
  border-radius: 14px;
  padding: 32px 38px 24px;
  box-shadow: 0 20px 60px rgba(0,0,0,0.35);
}
.card-head { margin-bottom: 20px; }
.card-head h2 { margin: 0 0 6px; font-size: 22px; font-weight: 700; color: #1f2d3d; letter-spacing: 1px; }
.card-head p { margin: 0; color: #8492a6; font-size: 13px; }

.submit-btn {
  width: 100%; height: 44px; font-size: 15px; letter-spacing: 4px;
  background: linear-gradient(90deg, #1e63b8 0%, #0fb8a3 100%);
  border: none; border-radius: 6px;
}
.submit-btn:hover { background: linear-gradient(90deg, #2a72c7 0%, #16cab3 100%); }
.bottom-row { text-align: center; color: #8492a6; font-size: 13px; }
.link { color: #1e63b8; cursor: pointer; text-decoration: none; }
.link:hover { color: #0fb8a3; }
.footer-tip { position: absolute; bottom: 16px; left: 0; right: 0; text-align: center; color: rgba(255,255,255,0.55); font-size: 12px; letter-spacing: 1px; }

:deep(.el-input__wrapper) { padding: 4px 12px; box-shadow: 0 0 0 1px #dde3ec inset; }
:deep(.el-input__wrapper.is-focus) { box-shadow: 0 0 0 1px #1e63b8 inset; }

@media (max-width: 900px) {
  .login-card.register { right: 50%; transform: translate(50%, -50%); width: calc(100vw - 40px); max-width: 400px; }
  .topbar .meta { display: none; }
}
</style>
