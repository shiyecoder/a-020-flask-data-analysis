<template>
  <div class="analysis-page">
    <div class="page-head">
      <div>
        <h2><el-icon><TrendCharts /></el-icon> 生存分析</h2>
        <p class="sub">基于 {{ data?.cards?.total?.toLocaleString() || 0 }} 例患者样本，多维度评估癌症生存率与风险因素</p>
      </div>
      <el-button type="primary" plain @click="load"><el-icon><Refresh /></el-icon> 刷新数据</el-button>
    </div>

    <div class="kpi-row">
      <div class="kpi-card kpi-1">
        <div class="kpi-icon"><el-icon :size="22"><User /></el-icon></div>
        <div><div class="kpi-num">{{ data?.cards?.total?.toLocaleString() || 0 }}</div><div class="kpi-label">研究样本</div></div>
      </div>
      <div class="kpi-card kpi-2">
        <div class="kpi-icon"><el-icon :size="22"><CircleCheck /></el-icon></div>
        <div><div class="kpi-num">{{ data?.cards?.alive?.toLocaleString() || 0 }}</div><div class="kpi-label">存活人数</div></div>
      </div>
      <div class="kpi-card kpi-3">
        <div class="kpi-icon"><el-icon :size="22"><WarnTriangleFilled /></el-icon></div>
        <div><div class="kpi-num">{{ data?.cards?.dead?.toLocaleString() || 0 }}</div><div class="kpi-label">死亡人数</div></div>
      </div>
      <div class="kpi-card kpi-4">
        <div class="kpi-icon"><el-icon :size="22"><Histogram /></el-icon></div>
        <div><div class="kpi-num">{{ data?.cards?.rate || 0 }}%</div><div class="kpi-label">总体存活率</div></div>
      </div>
    </div>

    <div class="grid-3">
      <el-card class="chart-card" shadow="never">
        <template #header><span class="ct">生存曲线 (Kaplan-Meier)</span></template>
        <div ref="c1" class="chart"></div>
        <div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.km }}</span></div>
      </el-card>
      <el-card class="chart-card" shadow="never">
        <template #header><span class="ct">分期生存率对比</span></template>
        <div ref="c2" class="chart"></div>
        <div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.stage }}</span></div>
      </el-card>
      <el-card class="chart-card" shadow="never">
        <template #header><span class="ct">生存月数分布</span></template>
        <div ref="c3" class="chart"></div>
        <div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.dist }}</span></div>
      </el-card>
      <el-card class="chart-card" shadow="never">
        <template #header><span class="ct">年龄段存活率</span></template>
        <div ref="c4" class="chart"></div>
        <div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.age }}</span></div>
      </el-card>
      <el-card class="chart-card" shadow="never">
        <template #header><span class="ct">性别生存对比</span></template>
        <div ref="c5" class="chart"></div>
        <div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.sex }}</span></div>
      </el-card>
      <el-card class="chart-card" shadow="never">
        <template #header><span class="ct">死亡者原发部位 TOP10</span></template>
        <div ref="c6" class="chart"></div>
        <div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.cods }}</span></div>
      </el-card>
    </div>
  </div>
</template>

<script setup>
import { onMounted, onUnmounted, ref, nextTick, computed } from 'vue'
import * as echarts from 'echarts'
import api from '@/utils/request'

const data = ref(null)
const c1=ref(),c2=ref(),c3=ref(),c4=ref(),c5=ref(),c6=ref()
let charts=[]

const summary = computed(()=>{
  const d = data.value; if(!d) return {}
  const km = d.km || []; const last = km[km.length-1]
  const sr = (d.stageRate||[]).slice().sort((a,b)=>b.rate-a.rate)
  const ar = (d.ageRate||[]).slice().sort((a,b)=>b.rate-a.rate)
  const sx = d.sexRate||[]
  const distMaxIdx = (d.survDist||[]).indexOf(Math.max(...(d.survDist||[0])))
  const cods = d.cods||[]
  return {
    km: last ? `末期(${last.month}月) 生存率为 ${(last.rate*100).toFixed(1)}%，共 ${km.length} 个时间点。` : '暂无数据',
    stage: sr.length ? `生存率最高的分期为${sr[0].name}（${sr[0].rate}%），最低为${sr[sr.length-1].name}（${sr[sr.length-1].rate}%）。` : '暂无数据',
    dist: distMaxIdx>=0 ? `生存月数集中分布在${d.survLabels[distMaxIdx]}，共覆盖 ${d.cards.total.toLocaleString()} 例。` : '暂无数据',
    age: ar.length ? `${ar[0].name}年龄段存活率最高（${ar[0].rate}%），随年龄增长存活率总体下降。` : '暂无数据',
    sex: sx.length ? `男性存活率 ${sx.find(s=>s.name==='男')?.rate||0}%，女性 ${sx.find(s=>s.name==='女')?.rate||0}%。` : '暂无数据',
    cods: cods.length ? `死亡者中原发部位以${cods[0].name}最多（${cods[0].value.toLocaleString()} 例），共统计 TOP${cods.length}。` : '暂无数据'
  }
})
async function load(){
  const r = await api.get('/analysis/screen/survival')
  data.value = r.data
  await nextTick(); render()
}
function render(){
  charts.forEach(c=>c.dispose()); charts=[]
  const ch1 = echarts.init(c1.value)
  ch1.setOption({
    tooltip:{trigger:'axis'},
    grid:{left:50,right:20,top:30,bottom:40,containLabel:true},
    xAxis:{type:'value',name:'月份'},
    yAxis:{type:'value',min:0,max:1,name:'生存率'},
    series:[{type:'line',step:'end',symbol:'none',data:data.value.km.map(p=>[p.month,p.rate]),
      lineStyle:{width:3,color:'#1e63b8'},
      areaStyle:{color:new echarts.graphic.LinearGradient(0,0,0,1,[{offset:0,color:'rgba(30,99,184,0.35)'},{offset:1,color:'rgba(30,99,184,0)'}])}}]
  }); charts.push(ch1)

  const ch2 = echarts.init(c2.value)
  ch2.setOption({
    tooltip:{trigger:'axis'},
    grid:{left:50,right:20,top:30,bottom:60,containLabel:true},
    xAxis:{type:'category',data:data.value.stageRate.map(s=>s.name),axisLabel:{rotate:20}},
    yAxis:{type:'value',max:100,name:'存活率(%)'},
    series:[{type:'bar',data:data.value.stageRate.map(s=>s.rate),
      itemStyle:{color:new echarts.graphic.LinearGradient(0,0,0,1,[{offset:0,color:'#14a866'},{offset:1,color:'#0d7a4a'}]),borderRadius:[6,6,0,0]},
      label:{show:true,position:'top',formatter:'{c}%'}}]
  }); charts.push(ch2)

  const ch3 = echarts.init(c3.value)
  ch3.setOption({
    tooltip:{trigger:'axis'},
    grid:{left:50,right:20,top:30,bottom:50,containLabel:true},
    xAxis:{type:'category',data:data.value.survLabels,axisLabel:{rotate:30,fontSize:11}},
    yAxis:{type:'value'},
    series:[{type:'bar',data:data.value.survDist,
      itemStyle:{color:new echarts.graphic.LinearGradient(0,0,0,1,[{offset:0,color:'#1e63b8'},{offset:1,color:'#0fb8a3'}]),borderRadius:[6,6,0,0]}}]
  }); charts.push(ch3)

  const ch4 = echarts.init(c4.value)
  ch4.setOption({
    tooltip:{trigger:'axis'},
    grid:{left:50,right:20,top:30,bottom:60,containLabel:true},
    xAxis:{type:'category',data:data.value.ageRate.map(a=>a.name),axisLabel:{rotate:30,fontSize:10}},
    yAxis:{type:'value',max:100,name:'存活率(%)'},
    series:[{type:'line',data:data.value.ageRate.map(a=>a.rate),smooth:true,symbol:'circle',symbolSize:8,
      itemStyle:{color:'#d99a23'},lineStyle:{width:3,color:'#d99a23'},
      areaStyle:{color:new echarts.graphic.LinearGradient(0,0,0,1,[{offset:0,color:'rgba(217,154,35,0.4)'},{offset:1,color:'rgba(217,154,35,0)'}])}}]
  }); charts.push(ch4)

  const ch5 = echarts.init(c5.value)
  ch5.setOption({
    tooltip:{trigger:'axis'},
    legend:{top:0},
    grid:{left:50,right:20,top:40,bottom:30,containLabel:true},
    xAxis:{type:'category',data:data.value.sexRate.map(s=>s.name)},
    yAxis:{type:'value'},
    series:[
      {name:'存活',type:'bar',stack:'a',data:data.value.sexRate.map(s=>s.alive),itemStyle:{color:'#14a866'}},
      {name:'死亡',type:'bar',stack:'a',data:data.value.sexRate.map(s=>s.dead),itemStyle:{color:'#d44545'}}
    ]
  }); charts.push(ch5)

  const ch6 = echarts.init(c6.value)
  ch6.setOption({
    tooltip:{trigger:'axis'},
    grid:{left:140,right:30,top:10,bottom:30},
    xAxis:{type:'value'},
    yAxis:{type:'category',inverse:true,data:data.value.cods.map(c=>c.name),axisLabel:{width:130,overflow:'truncate'}},
    series:[{type:'bar',data:data.value.cods.map(c=>c.value),
      itemStyle:{color:new echarts.graphic.LinearGradient(0,0,1,0,[{offset:0,color:'#d44545'},{offset:1,color:'#a8071a'}]),borderRadius:[0,4,4,0]},
      label:{show:true,position:'right'}}]
  }); charts.push(ch6)
}
function onResize(){ charts.forEach(c=>c.resize()) }
onMounted(()=>{ load(); window.addEventListener('resize',onResize) })
onUnmounted(()=>{ window.removeEventListener('resize',onResize); charts.forEach(c=>c.dispose()) })
</script>

<style scoped>
.analysis-page { padding: 16px 20px; }
.page-head { display:flex;justify-content:space-between;align-items:center;margin-bottom:16px; }
.page-head h2 { margin:0;font-size:20px;color:var(--text-primary);display:flex;align-items:center;gap:8px; }
.page-head h2 .el-icon { color: var(--primary); }
.sub { margin:6px 0 0;color:var(--text-secondary);font-size:13px; }
.kpi-row { display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-bottom:16px; }
.kpi-card { background:#fff;border-radius:8px;padding:18px 20px;display:flex;align-items:center;gap:14px;
  box-shadow:0 2px 8px rgba(31,45,61,0.06); border-left:4px solid; }
.kpi-1 { border-color:#1e63b8; } .kpi-1 .kpi-icon { background:rgba(30,99,184,0.1); color:#1e63b8; }
.kpi-2 { border-color:#14a866; } .kpi-2 .kpi-icon { background:rgba(20,168,102,0.1); color:#14a866; }
.kpi-3 { border-color:#d44545; } .kpi-3 .kpi-icon { background:rgba(212,69,69,0.1); color:#d44545; }
.kpi-4 { border-color:#0fb8a3; } .kpi-4 .kpi-icon { background:rgba(15,184,163,0.1); color:#0fb8a3; }
.kpi-icon { width:44px;height:44px;border-radius:8px;display:flex;align-items:center;justify-content:center; }
.kpi-num { font-size:24px;font-weight:700;color:var(--text-primary);line-height:1; }
.kpi-label { font-size:12px;color:var(--text-secondary);margin-top:6px; }
.grid-3 { display:grid;grid-template-columns:repeat(3,1fr);gap:14px; }
.chart-card { border-radius:8px;border:1px solid var(--border); }
.chart-card :deep(.el-card__header) { padding: 12px 16px; border-bottom:1px solid var(--border); }
.chart-card :deep(.el-card__body) { padding: 12px; }
.ct { font-size:14px;font-weight:600;color:var(--text-primary); }
.chart { height: 280px; }
.summary { margin-top:10px;padding:10px 12px;background:#f0f7ff;border-left:3px solid #1e63b8;
  border-radius:4px;color:#475669;font-size:12px;line-height:1.6;display:flex;align-items:flex-start;gap:6px; }
.summary .el-icon { color:#1e63b8;margin-top:2px;flex-shrink:0; }
</style>
