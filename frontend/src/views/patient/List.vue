<template>
  <div class="page-container">
    <!-- 搜索栏 -->
    <div class="search-bar">
      <el-form :inline="true" :model="query">
        <el-form-item label="患者ID"><el-input v-model="query.patientId" class="search-input" placeholder="请输入" clearable /></el-form-item>
        <el-form-item label="性别">
          <el-select v-model="query.sex" class="search-select" placeholder="全部" clearable>
            <el-option v-for="s in opts.sexes" :key="s.value" :label="s.label" :value="s.value" />
          </el-select>
        </el-form-item>
        <el-form-item label="年龄">
          <el-select v-model="query.ageSingle" class="search-select" placeholder="全部" clearable filterable>
            <el-option v-for="a in opts.ageSingles" :key="a.value" :label="a.label" :value="a.value" />
          </el-select>
        </el-form-item>
        <el-form-item label="原发部位">
          <el-select v-model="query.primarySite" class="search-select" placeholder="全部" clearable filterable>
            <el-option v-for="s in opts.sites" :key="s.value" :label="s.label" :value="s.value" />
          </el-select>
        </el-form-item>
        <el-form-item label="诊断年份">
          <el-select v-model="query.yearDiagnosis" class="search-select" placeholder="全部" clearable>
            <el-option v-for="y in opts.years" :key="y" :label="y" :value="y" />
          </el-select>
        </el-form-item>
        <el-form-item label="生存状态">
          <el-select v-model="query.vitalStatus" class="search-select" placeholder="全部" clearable>
            <el-option v-for="v in opts.vitals" :key="v.value" :label="v.label" :value="v.value" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" :icon="Search" @click="onSearch">查询</el-button>
          <el-button :icon="Refresh" @click="onReset">重置</el-button>
          <el-button type="success" :icon="Plus" @click="openAdd">新增</el-button>
        </el-form-item>
      </el-form>
    </div>

    <!-- 表格 -->
    <div class="table-card">
      <el-table :data="list" v-loading="loading" stripe border>
        <el-table-column type="index" label="#" width="55" />
        <el-table-column prop="patientId" label="患者ID" />
        <el-table-column prop="sexCn" label="性别" width="80" />
        <el-table-column prop="ageSingleCn" label="年龄" width="100" />
        <el-table-column prop="raceCn" label="种族" show-overflow-tooltip />
        <el-table-column prop="yearDiagnosis" label="诊断年份" width="100" />
        <el-table-column prop="primarySiteCn" label="原发部位" show-overflow-tooltip />
        <el-table-column prop="ajccStageCn" label="AJCC分期" width="100" />
        <el-table-column prop="gradeCn" label="分化等级" width="120" show-overflow-tooltip />
        <el-table-column prop="vitalStatusCn" label="生存状态" width="100">
          <template #default="{row}">
            <el-tag :type="row.vitalStatus==='Alive'?'success':'danger'" size="small">{{ row.vitalStatusCn }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="survivalMonths" label="生存月数" />
        <el-table-column label="创建时间">
          <template #default="{row}">{{ $formatTime(row.createTime) }}</template>
        </el-table-column>
        <el-table-column label="操作" fixed="right" width="200">
          <template #default="{row}">
            <el-button link type="primary" @click="openView(row)">查看</el-button>
            <el-button link type="primary" @click="openEdit(row)">编辑</el-button>
            <el-button link type="danger" @click="onDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
      <div class="pagination-wrap">
        <el-pagination
          v-model:current-page="query.current" v-model:page-size="query.size"
          :page-sizes="[10,20,50,100]" :total="total"
          layout="total, sizes, prev, pager, next, jumper"
          @size-change="loadList" @current-change="loadList" />
      </div>
    </div>

    <!-- 新增/编辑/查看 弹窗 -->
    <el-dialog v-model="dialog.visible" :title="dialog.title" width="780px" :close-on-click-modal="false">
      <el-form :model="form" label-width="100px" :disabled="dialog.mode==='view'">
        <el-row :gutter="16">
          <el-col :span="12"><el-form-item label="患者ID"><el-input v-model="form.patientId" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="性别"><el-input v-model="form.sex" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="年龄(文本)"><el-input v-model="form.ageSingle" placeholder="如 70 years" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="年龄(数值)"><el-input-number v-model="form.age" :min="0" :max="120" controls-position="right" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="种族"><el-input v-model="form.race" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="诊断年份"><el-input v-model="form.yearDiagnosis" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="原发部位"><el-input v-model="form.primarySite" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="AJCC分期"><el-input v-model="form.ajccStage" /></el-form-item></el-col>
          <el-col :span="8"><el-form-item label="AJCC T"><el-input v-model="form.ajccT" /></el-form-item></el-col>
          <el-col :span="8"><el-form-item label="AJCC N"><el-input v-model="form.ajccN" /></el-form-item></el-col>
          <el-col :span="8"><el-form-item label="AJCC M"><el-input v-model="form.ajccM" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="手术"><el-input v-model="form.surgery" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="放疗"><el-input v-model="form.radiation" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="化疗"><el-input v-model="form.chemotherapy" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="生存月数"><el-input v-model="form.survivalMonths" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="生存状态"><el-input v-model="form.vitalStatus" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="组织学类型"><el-input v-model="form.histologicType" /></el-form-item></el-col>
          <el-col :span="24"><el-form-item label="分化等级"><el-input v-model="form.grade" /></el-form-item></el-col>
        </el-row>
      </el-form>
      <template #footer>
        <el-button @click="dialog.visible=false">取消</el-button>
        <el-button v-if="dialog.mode!=='view'" type="primary" @click="onSave">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { Search, Refresh, Plus } from '@element-plus/icons-vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { apiPatientPage, apiPatientAdd, apiPatientUpdate, apiPatientDelete, apiPatientOptions } from '@/api'

const list = ref([])
const total = ref(0)
const loading = ref(false)
const opts = reactive({sites:[],ageSingles:[],sexes:[],vitals:[],years:[],races:[],stages:[],grades:[]})
const query = reactive({ current:1, size:10, patientId:'', sex:'', ageSingle:'', primarySite:'', yearDiagnosis:'', vitalStatus:'', grade:'' })
const form = reactive({})
const dialog = reactive({visible:false, title:'', mode:'add'})

async function loadList() {
  loading.value = true
  try {
    const res = await apiPatientPage(query)
    list.value = res.data.records
    total.value = res.data.total
  } finally { loading.value = false }
}
function onSearch(){ query.current=1; loadList() }
function onReset(){
  Object.assign(query,{current:1,patientId:'',sex:'',ageSingle:'',primarySite:'',yearDiagnosis:'',vitalStatus:'',grade:''})
  loadList()
}
function openAdd(){
  dialog.mode='add'; dialog.title='新增患者数据'; dialog.visible=true
  Object.keys(form).forEach(k=>delete form[k])
}
function openEdit(row){
  dialog.mode='edit'; dialog.title='编辑患者数据'; dialog.visible=true
  Object.assign(form, row)
}
function openView(row){
  dialog.mode='view'; dialog.title='查看患者数据'; dialog.visible=true
  Object.assign(form, row)
}
async function onSave(){
  if (dialog.mode==='add') {
    await apiPatientAdd(form); ElMessage.success('添加成功')
  } else {
    await apiPatientUpdate(form.id, form); ElMessage.success('更新成功')
  }
  dialog.visible = false; loadList()
}
async function onDelete(row){
  await ElMessageBox.confirm(`确认删除患者 ${row.patientId} ?`,'提示',{type:'warning'})
  await apiPatientDelete(row.id); ElMessage.success('删除成功'); loadList()
}

onMounted(async () => {
  const res = await apiPatientOptions(); Object.assign(opts, res.data)
  loadList()
})
</script>
