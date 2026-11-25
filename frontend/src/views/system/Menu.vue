<template>
  <div class="page-container">
    <div class="table-card">
      <div style="margin-bottom:12px;display:flex;justify-content:space-between;">
        <span class="card-title">系统菜单</span>
        <el-button type="success" @click="openAdd(0)">新增顶级菜单</el-button>
      </div>
      <el-table :data="list" row-key="id" border default-expand-all
                :tree-props="{children:'children'}">
        <el-table-column prop="menuName" label="菜单名称"/>
        <el-table-column prop="icon" label="图标">
          <template #default="{row}"><el-icon v-if="row.icon"><component :is="row.icon"/></el-icon></template>
        </el-table-column>
        <el-table-column prop="menuCode" label="权限标识"/>
        <el-table-column label="类型">
          <template #default="{row}">{{ {1:'目录',2:'菜单',3:'按钮'}[row.menuType] }}</template>
        </el-table-column>
        <el-table-column prop="path" label="路由"/>
        <el-table-column prop="sortOrder" label="排序" width="80"/>
        <el-table-column label="可见">
          <template #default="{row}">
            <el-tag :type="row.visible===1?'success':'info'">{{ row.visible===1?'显示':'隐藏' }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" fixed="right" width="220">
          <template #default="{row}">
            <el-button link type="primary" @click="openAdd(row.id)">新增子菜单</el-button>
            <el-button link type="primary" @click="openEdit(row)">编辑</el-button>
            <el-button link type="danger" @click="onDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>
    <el-dialog v-model="dialog.visible" :title="dialog.title" width="560px" :close-on-click-modal="false">
      <el-form :model="form" label-width="100px">
        <el-form-item label="父菜单"><el-input v-model="form.parentId"/></el-form-item>
        <el-form-item label="菜单名称"><el-input v-model="form.menuName"/></el-form-item>
        <el-form-item label="权限标识"><el-input v-model="form.menuCode"/></el-form-item>
        <el-form-item label="类型">
          <el-select v-model="form.menuType" style="width:100%;">
            <el-option :value="1" label="目录"/><el-option :value="2" label="菜单"/><el-option :value="3" label="按钮"/>
          </el-select>
        </el-form-item>
        <el-form-item label="图标"><el-input v-model="form.icon"/></el-form-item>
        <el-form-item label="路由"><el-input v-model="form.path"/></el-form-item>
        <el-form-item label="组件"><el-input v-model="form.component"/></el-form-item>
        <el-form-item label="排序"><el-input-number v-model="form.sortOrder" :min="0"/></el-form-item>
        <el-form-item label="可见">
          <el-radio-group v-model="form.visible"><el-radio :value="1">显示</el-radio><el-radio :value="0">隐藏</el-radio></el-radio-group>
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
import { apiMenuTree, apiMenuAdd, apiMenuUpdate, apiMenuDelete } from '@/api'
const list = ref([])
const form = reactive({parentId:0,menuName:'',menuCode:'',menuType:2,icon:'',path:'',component:'',sortOrder:0,visible:1,status:1})
const dialog = reactive({visible:false,title:'',mode:'add'})
async function load(){ const r=await apiMenuTree(); list.value=r.data }
function reset(){ Object.assign(form,{id:undefined,parentId:0,menuName:'',menuCode:'',menuType:2,icon:'',path:'',component:'',sortOrder:0,visible:1,status:1}) }
function openAdd(pid){ reset(); form.parentId=pid; dialog.mode='add'; dialog.title='新增菜单'; dialog.visible=true }
function openEdit(row){ Object.assign(form,row); dialog.mode='edit'; dialog.title='编辑菜单'; dialog.visible=true }
async function onSave(){
  if(dialog.mode==='add') await apiMenuAdd(form)
  else await apiMenuUpdate(form.id, form)
  ElMessage.success('保存成功'); dialog.visible=false; load()
}
async function onDelete(row){
  await ElMessageBox.confirm(`删除「${row.menuName}」?`,'提示',{type:'warning'})
  await apiMenuDelete(row.id); ElMessage.success('删除成功'); load()
}
onMounted(load)
</script>
