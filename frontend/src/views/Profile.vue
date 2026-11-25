<template>
  <div class="page-container">
    <el-row :gutter="16">
      <el-col :span="8">
        <el-card>
          <div class="card-title">个人头像</div>
          <div style="text-align:center;padding:20px;">
            <el-avatar :size="120" :src="form.avatar">
              <el-icon size="60"><UserFilled/></el-icon>
            </el-avatar>
            <div style="margin-top:16px;">
              <el-upload action="/api/upload" :headers="headers" :show-file-list="false"
                         :on-success="onUploadSuccess" accept="image/*">
                <el-button type="primary" size="small">更换头像</el-button>
              </el-upload>
            </div>
            <div style="margin-top:24px;color:#1f2d3d;font-size:18px;font-weight:600;">{{ form.nickname || form.username }}</div>
            <div style="color:#8492a6;margin-top:4px;">{{ form.email || '未设置邮箱' }}</div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="16">
        <el-card>
          <el-tabs v-model="active">
            <el-tab-pane label="基本信息" name="info">
              <el-form :model="form" label-width="80px" style="max-width:480px;">
                <el-form-item label="账号"><el-input v-model="form.username" disabled/></el-form-item>
                <el-form-item label="昵称"><el-input v-model="form.nickname"/></el-form-item>
                <el-form-item label="邮箱"><el-input v-model="form.email"/></el-form-item>
                <el-form-item label="手机"><el-input v-model="form.phone"/></el-form-item>
                <el-form-item label="性别">
                  <el-radio-group v-model="form.sex">
                    <el-radio :value="1">男</el-radio>
                    <el-radio :value="2">女</el-radio>
                  </el-radio-group>
                </el-form-item>
                <el-form-item>
                  <el-button type="primary" @click="onSaveInfo">保存修改</el-button>
                </el-form-item>
              </el-form>
            </el-tab-pane>
            <el-tab-pane label="修改密码" name="pwd">
              <el-form :model="pwd" label-width="100px" style="max-width:480px;">
                <el-form-item label="原密码"><el-input v-model="pwd.oldPassword" type="password" show-password/></el-form-item>
                <el-form-item label="新密码"><el-input v-model="pwd.newPassword" type="password" show-password/></el-form-item>
                <el-form-item label="确认密码"><el-input v-model="pwd.confirmPassword" type="password" show-password/></el-form-item>
                <el-form-item>
                  <el-button type="primary" @click="onSavePwd">提交</el-button>
                </el-form-item>
              </el-form>
            </el-tab-pane>
          </el-tabs>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>
<script setup>
import { reactive, ref, onMounted, computed } from 'vue'
import { ElMessage } from 'element-plus'
import { useUserStore } from '@/store/user'
import { apiUpdateProfile, apiChangePwd } from '@/api'

const us = useUserStore()
const active = ref('info')
const form = reactive({username:'',nickname:'',email:'',phone:'',sex:1,avatar:''})
const pwd = reactive({oldPassword:'',newPassword:'',confirmPassword:''})
const headers = computed(()=>({Authorization:'Bearer '+localStorage.getItem('token')}))

onMounted(async ()=>{
  await us.fetchUserInfo()
  Object.assign(form, us.userInfo)
})

async function onUploadSuccess(res){
  if(res.code===200){
    form.avatar = res.data.url
    await apiUpdateProfile({avatar: form.avatar})
    us.setUserInfo({avatar: form.avatar})
    ElMessage.success('头像更新成功')
  }
}
async function onSaveInfo(){
  await apiUpdateProfile({nickname:form.nickname,email:form.email,phone:form.phone,sex:form.sex})
  us.setUserInfo({nickname:form.nickname,email:form.email,phone:form.phone,sex:form.sex})
  ElMessage.success('保存成功')
}
async function onSavePwd(){
  if(!pwd.oldPassword || !pwd.newPassword){ ElMessage.warning('请填写完整'); return }
  if(pwd.newPassword!==pwd.confirmPassword){ ElMessage.warning('两次密码不一致'); return }
  await apiChangePwd({oldPassword:pwd.oldPassword,newPassword:pwd.newPassword})
  ElMessage.success('密码修改成功，请重新登录')
  setTimeout(()=>{ us.logout(); location.hash='#/login' },1000)
}
</script>
