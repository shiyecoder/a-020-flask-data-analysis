<template>
  <div class="researcher-home">
    <!-- 欢迎横幅 -->
    <div class="welcome-banner">
      <div class="welcome-text">
        <h2>欢迎回来，{{ us.userInfo?.nickname || us.userInfo?.username }} 👋</h2>
        <p>您正在使用科研人员工作台，可深入开展数据探索与生存分析研究</p>
      </div>
      <div class="welcome-deco">
        <el-icon :size="80" style="opacity:.18;color:#fff"><DataAnalysis /></el-icon>
      </div>
    </div>

    <!-- 研究统计 -->
    <div class="stat-row">
      <el-card class="stat" shadow="never">
        <div class="stat-i" style="background:linear-gradient(135deg,#1e63b8,#0d4d99)"><el-icon :size="22"><User /></el-icon></div>
        <div><div class="stat-n">{{ cards.total?.toLocaleString() || 0 }}</div><div class="stat-l">研究样本</div></div>
      </el-card>
      <el-card class="stat" shadow="never">
        <div class="stat-i" style="background:linear-gradient(135deg,#0fb8a3,#08948a)"><el-icon :size="22"><CircleCheck /></el-icon></div>
        <div><div class="stat-n">{{ cards.alive?.toLocaleString() || 0 }}</div><div class="stat-l">存活样本</div></div>
      </el-card>
      <el-card class="stat" shadow="never">
        <div class="stat-i" style="background:linear-gradient(135deg,#d99a23,#a86d0f)"><el-icon :size="22"><PieChart /></el-icon></div>
        <div><div class="stat-n">{{ cards.sites || 0 }}</div><div class="stat-l">原发部位种类</div></div>
      </el-card>
      <el-card class="stat" shadow="never">
        <div class="stat-i" style="background:linear-gradient(135deg,#9254de,#531dab)"><el-icon :size="22"><Clock /></el-icon></div>
        <div><div class="stat-n">{{ cards.avgSurv || 0 }}</div><div class="stat-l">平均生存月</div></div>
      </el-card>
    </div>

    <!-- 快速入口 -->
    <el-card shadow="never" class="card">
      <template #header><span class="ct">研究工具快捷入口</span></template>
      <div class="entry-grid">
        <div class="entry" v-for="e in entries" :key="e.path" @click="go(e)">
          <el-icon :size="28" :style="{color:e.color}"><component :is="e.icon" /></el-icon>
          <div class="e-name">{{ e.name }}</div>
          <div class="e-desc">{{ e.desc }}</div>
        </div>
      </div>
    </el-card>

    <!-- 研究图表（2 个） -->
    <div class="grid-2">
      <el-card shadow="never" class="card">
        <template #header><span class="ct">癌症原发部位 TOP10</span></template>
        <div ref="c1" style="height:340px"></div>
      </el-card>
      <el-card shadow="never" class="card">
        <template #header><span class="ct">年度新增样本</span></template>
        <div ref="c2" style="height:340px"></div>
      </el-card>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref, nextTick } from 'vue'
import * as echarts from 'echarts'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/store/user'
import api from '@/utils/request'

const router = useRouter()
const us = useUserStore()
const cards = ref({})
const c1 = ref(), c2 = ref()

const entries = [
  { name:'生存分析', desc:'KM曲线、分期生存率', path:'/analysis/survival', icon:'TrendCharts', color:'#1e63b8' },
  { name:'治疗分析', desc:'手术/放疗/化疗对比', path:'/analysis/treatment', icon:'Cpu', color:'#0fb8a3' },
  { name:'分期分布', desc:'AJCC 分期', path:'/analysis/stage', icon:'Histogram', color:'#d99a23' },
  { name:'组织学分级', desc:'分级与组织学统计', path:'/analysis/histology', icon:'Connection', color:'#9254de' },
  { name:'综合大屏', desc:'全维度数据可视化', path:'/screen/overview', icon:'Monitor', color:'#36cfc9' },
  { name:'患者数据', desc:'查询/筛选病例', path:'/patient/list', icon:'User', color:'#d44545' }
]

function go(e){
  if (e.path.startsWith('/screen/')) window.open('/#'+e.path,'_blank')
  else router.push(e.path)
}

onMounted(async()=>{
  const r = await api.get('/analysis/screen/overview')
  cards.value = r.data.cards
  await nextTick()
  echarts.init(c1.value).setOption({
    tooltip:{trigger:'axis'},
    grid:{left:140,right:30,top:10,bottom:30},
    xAxis:{type:'value'},
    yAxis:{type:'category',inverse:true,data:r.data.topSites.map(s=>s.name),axisLabel:{width:130,overflow:'truncate'}},
    series:[{type:'bar',data:r.data.topSites.map(s=>s.value),
      itemStyle:{color:new echarts.graphic.LinearGradient(0,0,1,0,[{offset:0,color:'#1e63b8'},{offset:1,color:'#0fb8a3'}]),borderRadius:[0,4,4,0]},
      label:{show:true,position:'right'}}]
  })
  echarts.init(c2.value).setOption({
    tooltip:{trigger:'axis'},
    grid:{left:50,right:20,top:30,bottom:40,containLabel:true},
    xAxis:{type:'category',data:r.data.years.map(y=>y.year)},
    yAxis:{type:'value'},
    series:[{type:'line',data:r.data.years.map(y=>y.count),smooth:true,
      itemStyle:{color:'#0fb8a3'},lineStyle:{width:3,color:'#0fb8a3'},
      areaStyle:{color:new echarts.graphic.LinearGradient(0,0,0,1,[{offset:0,color:'rgba(15,184,163,0.4)'},{offset:1,color:'rgba(15,184,163,0)'}])}}]
  })
})
</script>

<style scoped>
.researcher-home { padding:16px 20px; }
.welcome-banner {
  background: linear-gradient(135deg,#1e63b8 0%,#0fb8a3 100%);
  color:#fff;border-radius:10px;padding:24px 28px;margin-bottom:16px;
  display:flex;justify-content:space-between;align-items:center;
  box-shadow: 0 4px 16px rgba(30,99,184,0.3);
}
.welcome-text h2 { margin:0;font-size:22px; }
.welcome-text p { margin:8px 0 0;opacity:.9;font-size:13px; }
.stat-row { display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-bottom:16px; }
.stat { display:flex;align-items:center;gap:14px;padding:6px;border-radius:8px; }
.stat :deep(.el-card__body) { display:flex;align-items:center;gap:14px;padding:16px; width:100%; }
.stat-i { width:48px;height:48px;border-radius:8px;display:flex;align-items:center;justify-content:center;color:#fff;flex-shrink:0; }
.stat-n { font-size:24px;font-weight:700;color:var(--text-primary);line-height:1; }
.stat-l { font-size:12px;color:var(--text-secondary);margin-top:6px; }
.card { border-radius:8px;border:1px solid var(--border);margin-bottom:16px; }
.ct { font-size:14px;font-weight:600;color:var(--text-primary); }
.entry-grid { display:grid;grid-template-columns:repeat(6,1fr);gap:12px; }
.entry { padding:18px 12px;text-align:center;background:#f7faff;border:1px solid var(--border);
  border-radius:8px;cursor:pointer;transition:.2s; }
.entry:hover { transform:translateY(-3px); box-shadow:0 6px 16px rgba(30,99,184,0.15); border-color:var(--primary); }
.e-name { margin-top:8px;font-size:14px;font-weight:600;color:var(--text-primary); }
.e-desc { margin-top:4px;font-size:12px;color:var(--text-secondary); }
.grid-2 { display:grid;grid-template-columns:1fr 1fr;gap:16px; }
</style>
