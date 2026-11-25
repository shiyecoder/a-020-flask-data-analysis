<template>
  <div class="page-container">
    <div class="search-bar">
      <el-form :inline="true" :model="query">
        <el-form-item label="标题"><el-input v-model="query.keyword" class="search-input" clearable /></el-form-item>
        <el-form-item>
          <el-button type="primary" @click="onSearch">查询</el-button>
          <el-button @click="onReset">重置</el-button>
          <el-button type="success" @click="openAdd">新增公告</el-button>
        </el-form-item>
      </el-form>
    </div>
    <div class="table-card">
      <el-table :data="list" v-loading="loading" stripe border>
        <el-table-column type="index" label="#" width="55" />
        <el-table-column label="封面">
          <template #default="{row}">
            <el-image v-if="row.cover" :src="row.cover" style="width:60px;height:40px;border-radius:4px;" fit="cover" :preview-src-list="[row.cover]" preview-teleported/>
            <span v-else style="color:#c5cdd9;">无</span>
          </template>
        </el-table-column>
        <el-table-column prop="title" label="标题" show-overflow-tooltip />
        <el-table-column prop="author" label="作者" />
        <el-table-column label="状态">
          <template #default="{row}">
            <el-tag :type="row.status===1?'success':'info'">{{ row.status===1?'已发布':'草稿' }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="创建时间">
          <template #default="{row}">{{ $formatTime(row.createTime) }}</template>
        </el-table-column>
        <el-table-column label="操作" fixed="right" width="220">
          <template #default="{row}">
            <el-button link type="primary" @click="openView(row)">查看</el-button>
            <el-button link type="primary" @click="openEdit(row)">编辑</el-button>
            <el-button link type="danger" @click="onDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
      <div class="pagination-wrap">
        <el-pagination v-model:current-page="query.current" v-model:page-size="query.size"
          :page-sizes="[10,20,50]" :total="total" layout="total, sizes, prev, pager, next, jumper"
          @size-change="loadList" @current-change="loadList"/>
      </div>
    </div>

    <el-dialog v-model="dialog.visible" :title="dialog.title" width="720px" :close-on-click-modal="false">
      <el-form :model="form" label-width="80px" :disabled="dialog.mode==='view'">
        <el-form-item label="标题"><el-input v-model="form.title" /></el-form-item>
        <el-form-item label="封面图">
          <el-upload action="/api/upload" :headers="headers" :show-file-list="false"
                     :on-success="onUploadSuccess" accept="image/*">
            <el-image v-if="form.cover" :src="form.cover" style="width:120px;height:80px;border-radius:4px;" fit="cover"/>
            <el-button v-else>上传图片</el-button>
          </el-upload>
        </el-form-item>
        <el-form-item label="状态">
          <el-radio-group v-model="form.status">
            <el-radio :value="1">发布</el-radio>
            <el-radio :value="0">草稿</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="内容">
          <el-input v-model="form.content" type="textarea" rows="8" placeholder="支持简单HTML标签" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialog.visible=false">取消</el-button>
        <el-button v-if="dialog.mode!=='view'" type="primary" @click="onSave">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>
<script setup>
import { reactive, ref, onMounted, computed } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { apiNoticePage, apiNoticeAdd, apiNoticeUpdate, apiNoticeDelete } from '@/api'

const list = ref([]); const total = ref(0); const loading = ref(false)
const query = reactive({ current:1, size:10, keyword:'' })
const form = reactive({ title:'', cover:'', content:'', status:1 })
const dialog = reactive({ visible:false, title:'', mode:'add' })
const headers = computed(()=>({Authorization:'Bearer '+localStorage.getItem('token')}))

async function loadList(){
  loading.value=true
  try{ const r=await apiNoticePage(query); list.value=r.data.records; total.value=r.data.total }
  finally{ loading.value=false }
}
function onSearch(){ query.current=1; loadList() }
function onReset(){ query.keyword=''; query.current=1; loadList() }
function reset(){ Object.assign(form,{id:undefined,title:'',cover:'',content:'',status:1}) }
function openAdd(){ reset(); dialog.mode='add'; dialog.title='新增公告'; dialog.visible=true }
function openEdit(row){ Object.assign(form,row); dialog.mode='edit'; dialog.title='编辑公告'; dialog.visible=true }
function openView(row){ Object.assign(form,row); dialog.mode='view'; dialog.title='查看公告'; dialog.visible=true }
function onUploadSuccess(res){ if(res.code===200){form.cover=res.data.url; ElMessage.success('上传成功')} }
async function onSave(){
  if(!form.title){ ElMessage.warning('请输入标题'); return }
  if(dialog.mode==='add') await apiNoticeAdd(form)
  else await apiNoticeUpdate(form.id, form)
  ElMessage.success('保存成功'); dialog.visible=false; loadList()
}
async function onDelete(row){
  await ElMessageBox.confirm(`删除「${row.title}」?`,'提示',{type:'warning'})
  await apiNoticeDelete(row.id); ElMessage.success('删除成功'); loadList()
}
onMounted(loadList)
</script>
