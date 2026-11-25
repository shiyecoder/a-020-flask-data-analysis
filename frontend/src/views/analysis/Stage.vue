<template>
  <div class="analysis-page">
    <div class="page-head">
      <div>
        <h2><el-icon><Histogram /></el-icon> 分期分布</h2>
        <p class="sub">从 AJCC 多维度展示癌症分期，并关联生存率分析</p>
      </div>
      <el-button type="primary" plain @click="load"><el-icon><Refresh /></el-icon> 刷新数据</el-button>
    </div>

    <div class="kpi-row">
      <div class="kpi-card kpi-1"><div class="kpi-icon"><el-icon :size="22"><User /></el-icon></div>
        <div><div class="kpi-num">{{ total.toLocaleString() }}</div><div class="kpi-label">病例总数</div></div></div>
      <div class="kpi-card kpi-2"><div class="kpi-icon"><el-icon :size="22"><Histogram /></el-icon></div>
        <div><div class="kpi-num">{{ ajcc.length }}</div><div class="kpi-label">AJCC 分期数</div></div></div>
      <div class="kpi-card kpi-3"><div class="kpi-icon"><el-icon :size="22"><PieChart /></el-icon></div>
        <div><div class="kpi-num">{{ ajccT.length }}</div><div class="kpi-label">T 分期种类</div></div></div>
      <div class="kpi-card kpi-4"><div class="kpi-icon"><el-icon :size="22"><DataLine /></el-icon></div>
        <div><div class="kpi-num">{{ topName }}</div><div class="kpi-label">最常见 AJCC 分期</div></div></div>
    </div>

    <div class="grid-3">
      <el-card class="chart-card" shadow="never"><template #header><span class="ct">AJCC 分期玫瑰图</span></template><div ref="c1" class="chart"></div><div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.rose }}</span></div></el-card>
      <el-card class="chart-card" shadow="never"><template #header><span class="ct">AJCC 分期柱状</span></template><div ref="c2" class="chart"></div><div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.bar }}</span></div></el-card>
      <el-card class="chart-card" shadow="never"><template #header><span class="ct">分期生存率</span></template><div ref="c3" class="chart"></div><div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.rate }}</span></div></el-card>
      <el-card class="chart-card" shadow="never"><template #header><span class="ct">T 分期分布</span></template><div ref="c4" class="chart"></div><div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.t }}</span></div></el-card>
      <el-card class="chart-card" shadow="never"><template #header><span class="ct">N 分期分布</span></template><div ref="c5" class="chart"></div><div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.n }}</span></div></el-card>
      <el-card class="chart-card" shadow="never"><template #header><span class="ct">M 分期分布</span></template><div ref="c6" class="chart"></div><div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.m }}</span></div></el-card>
    </div>
  </div>
</template>

<script setup>
import { onMounted, onUnmounted, ref, nextTick, computed } from 'vue'
import * as echarts from 'echarts'
import api from '@/utils/request'

const ajcc = ref([]), ajccT = ref([]), ajccN = ref([]), ajccM = ref([])
const stageRate = ref([])
const total = ref(0)
const c1=ref(),c2=ref(),c3=ref(),c4=ref(),c5=ref(),c6=ref()
let charts=[]
const palette = ['#1e63b8','#0fb8a3','#14a866','#d99a23','#d44545','#9254de','#f759ab','#13c2c2']

const topName = computed(()=> ajcc.value[0]?.name || '-')
const summary = computed(()=>{
  const aj = ajcc.value, t = ajccT.value, n = ajccN.value, m = ajccM.value
  const sr = stageRate.value.slice().sort((a,b)=>b.rate-a.rate)
  const T = total.value || 0
  return {
    rose: aj.length ? `玫瑰图显示 ${aj.length} 个 AJCC 分期，“${aj[0].name}” 占比最高。` : '暂无数据',
    bar: aj.length ? `${aj[0].name} 人数最多（${aj[0].value.toLocaleString()} 例，占 ${(aj[0].value*100/T).toFixed(1)}%）。` : '暂无数据',
    rate: sr.length ? `生存率最高：${sr[0].name}（${sr[0].rate}%）；最低：${sr[sr.length-1].name}（${sr[sr.length-1].rate}%）。` : '暂无数据',
    t: t.length ? `T 分期共 ${t.length} 种，以 ${t[0].name} 最多（${t[0].value.toLocaleString()} 例）。` : '暂无数据',
    n: n.length ? `N 分期共 ${n.length} 种，以 ${n[0].name} 最多（${n[0].value.toLocaleString()} 例）。` : '暂无数据',
    m: m.length ? `M 分期共 ${m.length} 种，以 ${m[0].name} 最多（${m[0].value.toLocaleString()} 例）。` : '暂无数据'
  }
})

async function load(){
  const [t, s] = await Promise.all([
    api.get('/analysis/stage'),
    api.get('/analysis/screen/survival')
  ])
  ajcc.value = t.data.ajcc || []
  ajccT.value = t.data.ajccT || []
  ajccN.value = t.data.ajccN || []
  ajccM.value = t.data.ajccM || []
  total.value = s.data.cards.total
  stageRate.value = s.data.stageRate || []
  await nextTick(); render()
}

function render(){
  charts.forEach(c=>c.dispose()); charts=[]

  const ch1 = echarts.init(c1.value)
  ch1.setOption({
    tooltip:{trigger:'item'}, legend:{type:'scroll',bottom:0}, color: palette,
    series:[{type:'pie',radius:['25%','70%'],center:['50%','45%'],roseType:'area',
      data:ajcc.value,label:{fontSize:11}}]
  }); charts.push(ch1)

  const ch2 = echarts.init(c2.value)
  ch2.setOption({
    tooltip:{trigger:'axis'},
    grid:{left:50,right:20,top:30,bottom:60,containLabel:true},
    xAxis:{type:'category',data:ajcc.value.map(a=>a.name),axisLabel:{rotate:30,fontSize:10}},
    yAxis:{type:'value'},
    series:[{type:'bar',data:ajcc.value.map(a=>a.value),
      itemStyle:{color:new echarts.graphic.LinearGradient(0,0,0,1,[{offset:0,color:'#1e63b8'},{offset:1,color:'#0fb8a3'}]),borderRadius:[4,4,0,0]}}]
  }); charts.push(ch2)

  const ch3 = echarts.init(c3.value)
  ch3.setOption({
    tooltip:{trigger:'axis'},
    grid:{left:50,right:20,top:30,bottom:50,containLabel:true},
    xAxis:{type:'category',data:stageRate.value.map(s=>s.name),axisLabel:{rotate:20}},
    yAxis:{type:'value',max:100,name:'存活率(%)'},
    series:[{type:'bar',data:stageRate.value.map(s=>s.rate),
      itemStyle:{color:new echarts.graphic.LinearGradient(0,0,0,1,[{offset:0,color:'#14a866'},{offset:1,color:'#0d7a4a'}]),borderRadius:[6,6,0,0]},
      label:{show:true,position:'top',formatter:'{c}%'}}]
  }); charts.push(ch3)

  const ch4 = echarts.init(c4.value)
  ch4.setOption({
    tooltip:{trigger:'item'}, legend:{bottom:0,type:'scroll'}, color: palette,
    series:[{type:'pie',radius:['40%','70%'],center:['50%','45%'],
      data: ajccT.value, label:{formatter:'{b}\n{d}%',fontSize:11}}]
  }); charts.push(ch4)

  const ch5 = echarts.init(c5.value)
  ch5.setOption({
    tooltip:{trigger:'item'}, legend:{bottom:0,type:'scroll'}, color: palette,
    series:[{type:'pie',radius:['40%','70%'],center:['50%','45%'],
      data: ajccN.value, label:{formatter:'{b}\n{d}%',fontSize:11}}]
  }); charts.push(ch5)

  const ch6 = echarts.init(c6.value)
  ch6.setOption({
    tooltip:{trigger:'item'}, legend:{bottom:0,type:'scroll'}, color: palette,
    series:[{type:'pie',radius:['40%','70%'],center:['50%','45%'],
      data: ajccM.value, label:{formatter:'{b}\n{d}%',fontSize:11}}]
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
.kpi-num { font-size:22px;font-weight:700;color:var(--text-primary);line-height:1; }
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
