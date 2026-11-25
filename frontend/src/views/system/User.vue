<template>
  <div class="page-container">
    <div class="search-bar">
      <el-form :inline="true" :model="query">
        <el-form-item label="关键字"><el-input v-model="query.keyword" class="search-input" placeholder="用户名/昵称" clearable /></el-form-item>
        <el-form-item label="状态">
          <el-select v-model="query.status" class="search-select" placeholder="全部" clearable>
            <el-option :value="1" label="启用"/><el-option :value="0" label="禁用"/>
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="onSearch">查询</el-button>
          <el-button @click="onReset">重置</el-button>
          <el-button type="success" @click="openAdd">新增用户</el-button>
        </el-form-item>
      </el-form>
    </div>

    <div class="table-card">
      <el-table :data="list" v-loading="loading" stripe border>
        <el-table-column type="index" label="#" width="55"/>
        <el-table-column label="头像">
          <template #default="{row}">
            <el-avatar :size="32" :src="row.avatar"><el-icon><UserFilled/></el-icon></el-avatar>
          </template>
        </el-table-column>
        <el-table-column prop="username" label="账号"/>
        <el-table-column prop="nickname" label="昵称"/>
        <el-table-column prop="email" label="邮箱"/>
        <el-table-column prop="phone" label="手机"/>
        <el-table-column label="性别">
          <template #default="{row}">{{ ['未知','男','女'][row.sex||0] }}</template>
        </el-table-column>
        <el-table-column prop="roleName" label="角色"/>
        <el-table-column label="状态">
          <template #default="{row}">
            <el-tag :type="row.status===1?'success':'danger'">{{ row.status===1?'启用':'禁用' }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="创建时间">
          <template #default="{row}">{{ $formatTime(row.createTime) }}</template>
        </el-table-column>
        <el-table-column label="操作" fixed="right" width="280">
          <template #default="{row}">
            <el-button link type="primary" @click="openEdit(row)">编辑</el-button>
            <el-button link type="warning" @click="onReset2(row)">重置密码</el-button>
            <el-button link type="danger" @click="onDelete(row)" :disabled="row.username==='admin'">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
      <div class="pagination-wrap">
        <el-pagination v-model:current-page="query.current" v-model:page-size="query.size"
          :page-sizes="[10,20,50]" :total="total" layout="total, sizes, prev, pager, next, jumper"
          @size-change="loadList" @current-change="loadList"/>
      </div>
    </div>

    <el-dialog v-model="dialog.visible" :title="dialog.title" width="560px" :close-on-click-modal="false">
      <el-form :model="form" label-width="90px">
        <el-form-item label="账号"><el-input v-model="form.username" :disabled="dialog.mode==='edit'"/></el-form-item>
        <el-form-item label="昵称"><el-input v-model="form.nickname"/></el-form-item>
        <el-form-item v-if="dialog.mode==='add'" label="密码"><el-input v-model="form.password" type="password" placeholder="不填默认123456"/></el-form-item>
        <el-form-item label="邮箱"><el-input v-model="form.email"/></el-form-item>
        <el-form-item label="手机"><el-input v-model="form.phone"/></el-form-item>
        <el-form-item label="性别">
          <el-radio-group v-model="form.sex"><el-radio :value="1">男</el-radio><el-radio :value="2">女</el-radio></el-radio-group>
        </el-form-item>
        <el-form-item label="角色">
          <el-select v-model="form.roleId" style="width:100%;">
            <el-option v-for="r in roles" :key="r.id" :label="r.roleName" :value="r.id"/>
          </el-select>
        </el-form-item>
        <el-form-item label="状态">
          <el-radio-group v-model="form.status"><el-radio :value="1">启用</el-radio><el-radio :value="0">禁用</el-radio></el-radio-group>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialog.visible=false">取消</el-button>
        <el-button type="primary" @click="onSave">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>
<script setup>
import { reactive, ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { apiUserPage, apiUserAdd, apiUserUpdate, apiUserDelete, apiUserReset, apiRoleList } from '@/api'

const list = ref([]); const total = ref(0); const loading = ref(false); const roles = ref([])
const query = reactive({current:1,size:10,keyword:'',status:''})
const form = reactive({username:'',nickname:'',password:'',email:'',phone:'',sex:1,roleId:3,status:1})
const dialog = reactive({visible:false,title:'',mode:'add'})

async function loadList(){
  loading.value=true
  try{ const r=await apiUserPage(query); list.value=r.data.records; total.value=r.data.total }
  finally{ loading.value=false }
}
function onSearch(){ query.current=1; loadList() }
function onReset(){ query.keyword=''; query.status=''; query.current=1; loadList() }
function reset(){ Object.assign(form,{id:undefined,username:'',nickname:'',password:'',email:'',phone:'',sex:1,roleId:3,status:1}) }
function openAdd(){ reset(); dialog.mode='add'; dialog.title='新增用户'; dialog.visible=true }
function openEdit(row){ Object.assign(form,row); dialog.mode='edit'; dialog.title='编辑用户'; dialog.visible=true }
async function onSave(){
  if(dialog.mode==='add'){ await apiUserAdd(form) } else { await apiUserUpdate(form.id, form) }
  ElMessage.success('保存成功'); dialog.visible=false; loadList()
}
async function onDelete(row){
  await ElMessageBox.confirm(`删除用户「${row.username}」?`,'提示',{type:'warning'})
  await apiUserDelete(row.id); ElMessage.success('删除成功'); loadList()
}
async function onReset2(row){
  await ElMessageBox.confirm(`重置「${row.username}」密码为 123456 ?`,'提示',{type:'warning'})
  await apiUserReset(row.id); ElMessage.success('重置成功')
}
onMounted(async ()=>{ const r=await apiRoleList(); roles.value=r.data; loadList() })
</script>
