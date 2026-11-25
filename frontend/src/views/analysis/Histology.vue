<template>
  <div class="analysis-page">
    <div class="page-head">
      <div>
        <h2><el-icon><Connection /></el-icon> 组织学分级</h2>
        <p class="sub">分化等级分布、组织学类型 TOP 与不同分级的存活率分析</p>
      </div>
      <el-button type="primary" plain @click="load"><el-icon><Refresh /></el-icon> 刷新数据</el-button>
    </div>

    <div class="kpi-row">
      <div class="kpi-card kpi-1"><div class="kpi-icon"><el-icon :size="22"><User /></el-icon></div>
        <div><div class="kpi-num">{{ cards.total?.toLocaleString() || 0 }}</div><div class="kpi-label">病例总数</div></div></div>
      <div class="kpi-card kpi-2"><div class="kpi-icon"><el-icon :size="22"><Histogram /></el-icon></div>
        <div><div class="kpi-num">{{ cards.grades || 0 }}</div><div class="kpi-label">分化等级数</div></div></div>
      <div class="kpi-card kpi-3"><div class="kpi-icon"><el-icon :size="22"><PieChart /></el-icon></div>
        <div><div class="kpi-num">{{ cards.histologies || 0 }}</div><div class="kpi-label">组织学类型数</div></div></div>
      <div class="kpi-card kpi-4"><div class="kpi-icon"><el-icon :size="22"><DataLine /></el-icon></div>
        <div><div class="kpi-num">{{ cards.topGrade || '-' }}</div><div class="kpi-label">最常见分化</div></div></div>
    </div>

    <div class="grid-3">
      <el-card class="chart-card" shadow="never"><template #header><span class="ct">分化等级玫瑰图</span></template><div ref="c1" class="chart"></div><div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.rose }}</span></div></el-card>
      <el-card class="chart-card" shadow="never"><template #header><span class="ct">分化等级数量</span></template><div ref="c2" class="chart"></div><div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.bar }}</span></div></el-card>
      <el-card class="chart-card" shadow="never"><template #header><span class="ct">分化等级存活率</span></template><div ref="c3" class="chart"></div><div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.rate }}</span></div></el-card>
      <el-card class="chart-card" shadow="never"><template #header><span class="ct">组织学类型 TOP15</span></template><div ref="c4" class="chart"></div><div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.histo }}</span></div></el-card>
      <el-card class="chart-card" shadow="never"><template #header><span class="ct">分级存活/死亡对比</span></template><div ref="c5" class="chart"></div><div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.stack }}</span></div></el-card>
      <el-card class="chart-card" shadow="never"><template #header><span class="ct">组织学类型存活率</span></template><div ref="c6" class="chart"></div><div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.histoRate }}</span></div></el-card>
    </div>
  </div>
</template>

<script setup>
import { onMounted, onUnmounted, ref, nextTick, computed } from 'vue'
import * as echarts from 'echarts'
import { apiHistology } from '@/api'

const cards = ref({})
const grades = ref([]), histologies = ref([])
const gradeRate = ref([]), histoRate = ref([])
const c1=ref(),c2=ref(),c3=ref(),c4=ref(),c5=ref(),c6=ref()
let charts=[]
const palette = ['#1e63b8','#0fb8a3','#14a866','#d99a23','#d44545','#9254de','#f759ab','#13c2c2']

const summary = computed(()=>{
  const g = grades.value, h = histologies.value
  const gr = gradeRate.value.slice().sort((a,b)=>b.rate-a.rate)
  const hr = histoRate.value.slice().sort((a,b)=>b.rate-a.rate)
  const T = cards.value?.total || 0
  return {
    rose: g.length ? `共 ${g.length} 种分化等级，“${g[0].name}”占比最高。` : '暂无数据',
    bar: g.length ? `${g[0].name} 人数最多（${g[0].value.toLocaleString()} 例，占 ${(g[0].value*100/T).toFixed(1)}%）。` : '暂无数据',
    rate: gr.length ? `存活率最高：${gr[0].name}（${gr[0].rate}%）；最低：${gr[gr.length-1].name}（${gr[gr.length-1].rate}%）。` : '暂无数据',
    histo: h.length ? `组织学类型 TOP 以 ICD-O-3 ${h[0].name} 最多（${h[0].value.toLocaleString()} 例），共 ${h.length} 种。` : '暂无数据',
    stack: gr.length ? `各分化等级中存活人数总计 ${gr.reduce((s,x)=>s+x.alive,0).toLocaleString()} 例。` : '暂无数据',
    histoRate: hr.length ? `存活率最高组织学类型 ${hr[0].name}（${hr[0].rate}%），最低 ${hr[hr.length-1].name}（${hr[hr.length-1].rate}%）。` : '暂无数据'
  }
})

async function load(){
  const r = await apiHistology()
  cards.value = r.data.cards || {}
  grades.value = r.data.grades || []
  histologies.value = r.data.histologies || []
  gradeRate.value = r.data.gradeRate || []
  histoRate.value = r.data.histoRate || []
  await nextTick(); render()
}

function render(){
  charts.forEach(c=>c.dispose()); charts=[]

  const ch1 = echarts.init(c1.value)
  ch1.setOption({
    tooltip:{trigger:'item'}, legend:{type:'scroll',bottom:0}, color: palette,
    series:[{type:'pie',radius:['25%','70%'],center:['50%','45%'],roseType:'area',
      data:grades.value,label:{fontSize:11}}]
  }); charts.push(ch1)

  const ch2 = echarts.init(c2.value)
  ch2.setOption({
    tooltip:{trigger:'axis'},
    grid:{left:50,right:20,top:30,bottom:60,containLabel:true},
    xAxis:{type:'category',data:grades.value.map(a=>a.name),axisLabel:{rotate:20,fontSize:10}},
    yAxis:{type:'value'},
    series:[{type:'bar',data:grades.value.map(a=>a.value),
      itemStyle:{color:new echarts.graphic.LinearGradient(0,0,0,1,[{offset:0,color:'#9254de'},{offset:1,color:'#531dab'}]),borderRadius:[4,4,0,0]}}]
  }); charts.push(ch2)

  const ch3 = echarts.init(c3.value)
  ch3.setOption({
    tooltip:{trigger:'axis'},
    grid:{left:50,right:20,top:30,bottom:50,containLabel:true},
    xAxis:{type:'category',data:gradeRate.value.map(s=>s.name),axisLabel:{rotate:15,fontSize:10}},
    yAxis:{type:'value',max:100,name:'存活率(%)'},
    series:[{type:'bar',data:gradeRate.value.map(s=>s.rate),
      itemStyle:{color:new echarts.graphic.LinearGradient(0,0,0,1,[{offset:0,color:'#14a866'},{offset:1,color:'#0d7a4a'}]),borderRadius:[6,6,0,0]},
      label:{show:true,position:'top',formatter:'{c}%'}}]
  }); charts.push(ch3)

  const ch4 = echarts.init(c4.value)
  ch4.setOption({
    tooltip:{trigger:'axis'},
    grid:{left:80,right:30,top:10,bottom:30},
    xAxis:{type:'value'},
    yAxis:{type:'category',inverse:true,data:histologies.value.map(a=>a.name)},
    series:[{type:'bar',data:histologies.value.map(a=>a.value),
      itemStyle:{color:new echarts.graphic.LinearGradient(0,0,1,0,[{offset:0,color:'#d99a23'},{offset:1,color:'#d4380d'}]),borderRadius:[0,4,4,0]},
      label:{show:true,position:'right'}}]
  }); charts.push(ch4)

  const ch5 = echarts.init(c5.value)
  ch5.setOption({
    tooltip:{trigger:'axis'},
    legend:{top:0},
    grid:{left:50,right:20,top:40,bottom:50,containLabel:true},
    xAxis:{type:'category',data:gradeRate.value.map(s=>s.name),axisLabel:{rotate:15,fontSize:10}},
    yAxis:{type:'value'},
    series:[
      {name:'存活',type:'bar',stack:'a',data:gradeRate.value.map(s=>s.alive),itemStyle:{color:'#14a866'}},
      {name:'其他',type:'bar',stack:'a',data:gradeRate.value.map(s=>s.total-s.alive),itemStyle:{color:'#d44545'}}
    ]
  }); charts.push(ch5)

  const ch6 = echarts.init(c6.value)
  ch6.setOption({
    tooltip:{trigger:'axis'},
    grid:{left:80,right:30,top:10,bottom:30,containLabel:true},
    xAxis:{type:'value',max:100,name:'存活率(%)'},
    yAxis:{type:'category',inverse:true,data:histoRate.value.map(s=>s.name)},
    series:[{type:'bar',data:histoRate.value.map(s=>s.rate),
      itemStyle:{color:new echarts.graphic.LinearGradient(0,0,1,0,[{offset:0,color:'#1e63b8'},{offset:1,color:'#0fb8a3'}]),borderRadius:[0,4,4,0]},
      label:{show:true,position:'right',formatter:'{c}%'}}]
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
.kpi-2 { border-color:#0fb8a3; } .kpi-2 .kpi-icon { background:rgba(15,184,163,0.1); color:#0fb8a3; }
.kpi-3 { border-color:#d99a23; } .kpi-3 .kpi-icon { background:rgba(217,154,35,0.1); color:#d99a23; }
.kpi-4 { border-color:#9254de; } .kpi-4 .kpi-icon { background:rgba(146,84,222,0.1); color:#9254de; }
.kpi-icon { width:44px;height:44px;border-radius:8px;display:flex;align-items:center;justify-content:center; }
.kpi-num { font-size:22px;font-weight:700;color:var(--text-primary);line-height:1;
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:200px; }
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
