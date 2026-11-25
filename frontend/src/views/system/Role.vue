<template>
  <div class="page-container">
    <div class="search-bar">
      <el-form :inline="true" :model="query">
        <el-form-item label="角色名"><el-input v-model="query.keyword" class="search-input" clearable/></el-form-item>
        <el-form-item>
          <el-button type="primary" @click="onSearch">查询</el-button>
          <el-button @click="onReset">重置</el-button>
          <el-button type="success" @click="openAdd">新增角色</el-button>
        </el-form-item>
      </el-form>
    </div>
    <div class="table-card">
      <el-table :data="list" v-loading="loading" stripe border>
        <el-table-column type="index" label="#" width="55"/>
        <el-table-column prop="roleName" label="角色名称"/>
        <el-table-column prop="roleCode" label="角色编码"/>
        <el-table-column prop="description" label="描述" show-overflow-tooltip/>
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
            <el-button link type="primary" @click="openMenu(row)">分配菜单</el-button>
            <el-button link type="primary" @click="openEdit(row)">编辑</el-button>
            <el-button link type="danger" @click="onDelete(row)" :disabled="row.roleCode==='admin'">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
      <div class="pagination-wrap">
        <el-pagination v-model:current-page="query.current" v-model:page-size="query.size"
          :page-sizes="[10,20,50]" :total="total" layout="total, sizes, prev, pager, next, jumper"
          @size-change="loadList" @current-change="loadList"/>
      </div>
    </div>

    <!-- 新增/编辑 -->
    <el-dialog v-model="dialog.visible" :title="dialog.title" width="500px" :close-on-click-modal="false">
      <el-form :model="form" label-width="90px">
        <el-form-item label="角色名称"><el-input v-model="form.roleName"/></el-form-item>
        <el-form-item label="角色编码"><el-input v-model="form.roleCode" :disabled="dialog.mode==='edit'"/></el-form-item>
        <el-form-item label="描述"><el-input v-model="form.description" type="textarea" rows="2"/></el-form-item>
        <el-form-item label="状态">
          <el-radio-group v-model="form.status"><el-radio :value="1">启用</el-radio><el-radio :value="0">禁用</el-radio></el-radio-group>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialog.visible=false">取消</el-button>
        <el-button type="primary" @click="onSave">保存</el-button>
      </template>
    </el-dialog>

    <!-- 分配菜单 -->
    <el-dialog v-model="menuDialog.visible" :title="`为「${menuDialog.role?.roleName}」分配菜单`" width="500px">
      <el-tree ref="treeRef" :data="menuTree" show-checkbox node-key="id"
               :props="{label:'menuName',children:'children'}" :default-checked-keys="checkedKeys" />
      <template #footer>
        <el-button @click="menuDialog.visible=false">取消</el-button>
        <el-button type="primary" @click="onSaveMenu">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>
<script setup>
import { reactive, ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { apiRolePage, apiRoleAdd, apiRoleUpdate, apiRoleDelete, apiRoleMenus, apiRoleAssign, apiMenuTreeAssign } from '@/api'

const list = ref([]); const total = ref(0); const loading = ref(false)
const query = reactive({current:1,size:10,keyword:''})
const form = reactive({roleName:'',roleCode:'',description:'',status:1})
const dialog = reactive({visible:false,title:'',mode:'add'})
const menuDialog = reactive({visible:false,role:null})
const menuTree = ref([])
const checkedKeys = ref([])
const treeRef = ref()

async function loadList(){
  loading.value=true
  try{ const r=await apiRolePage(query); list.value=r.data.records; total.value=r.data.total }
  finally{ loading.value=false }
}
function onSearch(){ query.current=1; loadList() }
function onReset(){ query.keyword=''; query.current=1; loadList() }
function reset(){ Object.assign(form,{id:undefined,roleName:'',roleCode:'',description:'',status:1}) }
function openAdd(){ reset(); dialog.mode='add'; dialog.title='新增角色'; dialog.visible=true }
function openEdit(row){ Object.assign(form,row); dialog.mode='edit'; dialog.title='编辑角色'; dialog.visible=true }
async function onSave(){
  if(dialog.mode==='add') await apiRoleAdd(form)
  else await apiRoleUpdate(form.id, form)
  ElMessage.success('保存成功'); dialog.visible=false; loadList()
}
async function onDelete(row){
  await ElMessageBox.confirm(`删除「${row.roleName}」?`,'提示',{type:'warning'})
  await apiRoleDelete(row.id); ElMessage.success('删除成功'); loadList()
}
async function openMenu(row){
  menuDialog.role = row
  const [t,m] = await Promise.all([apiMenuTreeAssign(), apiRoleMenus(row.id)])
  menuTree.value = t.data
  checkedKeys.value = m.data
  menuDialog.visible = true
}
async function onSaveMenu(){
  const ids = [...treeRef.value.getCheckedKeys(), ...treeRef.value.getHalfCheckedKeys()]
  await apiRoleAssign(menuDialog.role.id, {menuIds: ids})
  ElMessage.success('分配成功'); menuDialog.visible=false
}
onMounted(loadList)
</script>
