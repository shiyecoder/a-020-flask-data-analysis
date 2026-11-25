<template>
  <div class="analysis-page">
    <div class="page-head">
      <div>
        <h2><el-icon><Cpu /></el-icon> 治疗分析</h2>
        <p class="sub">分析患者手术、放疗、化疗等治疗方式的应用比例与组合分布</p>
      </div>
      <el-button type="primary" plain @click="load"><el-icon><Refresh /></el-icon> 刷新数据</el-button>
    </div>

    <div class="kpi-row">
      <div class="kpi-card kpi-1"><div class="kpi-icon"><el-icon :size="22"><User /></el-icon></div>
        <div><div class="kpi-num">{{ data?.cards?.total?.toLocaleString() || 0 }}</div><div class="kpi-label">患者总数</div></div></div>
      <div class="kpi-card kpi-2"><div class="kpi-icon"><el-icon :size="22"><Cpu /></el-icon></div>
        <div><div class="kpi-num">{{ data?.cards?.surgRate || 0 }}%</div><div class="kpi-label">手术率 ({{ data?.cards?.surgery?.toLocaleString() || 0 }})</div></div></div>
      <div class="kpi-card kpi-3"><div class="kpi-icon"><el-icon :size="22"><MagicStick /></el-icon></div>
        <div><div class="kpi-num">{{ data?.cards?.radRate || 0 }}%</div><div class="kpi-label">放疗率 ({{ data?.cards?.radiation?.toLocaleString() || 0 }})</div></div></div>
      <div class="kpi-card kpi-4"><div class="kpi-icon"><el-icon :size="22"><Promotion /></el-icon></div>
        <div><div class="kpi-num">{{ data?.cards?.chemoRate || 0 }}%</div><div class="kpi-label">化疗率 ({{ data?.cards?.chemo?.toLocaleString() || 0 }})</div></div></div>
    </div>

    <div class="grid-3">
      <el-card class="chart-card" shadow="never"><template #header><span class="ct">手术方式 TOP10</span></template><div ref="c1" class="chart"></div><div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.surg }}</span></div></el-card>
      <el-card class="chart-card" shadow="never"><template #header><span class="ct">放疗方式分布</span></template><div ref="c2" class="chart"></div><div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.rad }}</span></div></el-card>
      <el-card class="chart-card" shadow="never"><template #header><span class="ct">化疗情况</span></template><div ref="c3" class="chart"></div><div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.chemo }}</span></div></el-card>
      <el-card class="chart-card" shadow="never"><template #header><span class="ct">分化等级分布</span></template><div ref="c4" class="chart"></div><div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.grade }}</span></div></el-card>
      <el-card class="chart-card" shadow="never"><template #header><span class="ct">AJCC 分期分布</span></template><div ref="c5" class="chart"></div><div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.ajcc }}</span></div></el-card>
      <el-card class="chart-card" shadow="never"><template #header><span class="ct">组织学类型 TOP10</span></template><div ref="c6" class="chart"></div><div class="summary"><el-icon><InfoFilled /></el-icon><span>{{ summary.histo }}</span></div></el-card>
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
const palette = ['#1e63b8','#0fb8a3','#14a866','#d99a23','#d44545','#9254de','#f759ab','#13c2c2']

const summary = computed(()=>{
  const d = data.value; if(!d) return {}
  const total = d.cards?.total || 0
  const surg = d.surgeries||[]; const rad = d.radiations||[]
  const chemo = d.chemotherapies||[]; const yes = chemo.find(c=>c.name==='是')
  const grade = d.grades||[]; const ajcc = d.ajcc||[]; const histo = d.histologies||[]
  return {
    surg: surg.length ? `手术方式共 ${surg.length} 种，以"${surg[0].name}"使用最多（${surg[0].value.toLocaleString()} 例）。` : '暂无数据',
    rad: rad.length ? `放疗方式中以“${rad[0].name}”最多（${rad[0].value.toLocaleString()} 例），共 ${rad.length} 种。` : '暂无数据',
    chemo: yes ? `化疗人数 ${yes.value.toLocaleString()} 例，化疗率 ${(yes.value*100/total).toFixed(1)}%。` : '暂无数据',
    grade: grade.length ? `分化等级共 ${grade.length} 类，“${grade[0].name}”占比最高（${(grade[0].value*100/total).toFixed(1)}%）。` : '暂无数据',
    ajcc: ajcc.length ? `AJCC 分期中 ${ajcc[0].name} 最多（${ajcc[0].value.toLocaleString()} 例），共 ${ajcc.length} 个分期。` : '暂无数据',
    histo: histo.length ? `组织学类型以 ICD-O-3 代码 ${histo[0].name} 最常见（${histo[0].value.toLocaleString()} 例）。` : '暂无数据'
  }
})
async function load(){
  const r = await api.get('/analysis/screen/treatment')
  data.value = r.data
  await nextTick(); render()
}
function render(){
  charts.forEach(c=>c.dispose()); charts=[]
  const ch1 = echarts.init(c1.value)
  ch1.setOption({
    tooltip:{trigger:'axis'},
    grid:{left:140,right:30,top:10,bottom:30},
    xAxis:{type:'value'},
    yAxis:{type:'category',inverse:true,data:data.value.surgeries.map(s=>s.name),axisLabel:{width:130,overflow:'truncate'}},
    series:[{type:'bar',data:data.value.surgeries.map(s=>s.value),
      itemStyle:{color:new echarts.graphic.LinearGradient(0,0,1,0,[{offset:0,color:'#1e63b8'},{offset:1,color:'#0fb8a3'}]),borderRadius:[0,4,4,0]},
      label:{show:true,position:'right'}}]
  }); charts.push(ch1)

  const ch2 = echarts.init(c2.value)
  ch2.setOption({
    tooltip:{trigger:'axis'},
    grid:{left:140,right:30,top:10,bottom:30},
    xAxis:{type:'value'},
    yAxis:{type:'category',inverse:true,data:data.value.radiations.map(r=>r.name),axisLabel:{width:130,overflow:'truncate'}},
    series:[{type:'bar',data:data.value.radiations.map(r=>r.value),
      itemStyle:{color:new echarts.graphic.LinearGradient(0,0,1,0,[{offset:0,color:'#d99a23'},{offset:1,color:'#d4380d'}]),borderRadius:[0,4,4,0]},
      label:{show:true,position:'right'}}]
  }); charts.push(ch2)

  const ch3 = echarts.init(c3.value)
  ch3.setOption({
    tooltip:{trigger:'item'},
    legend:{bottom:0},
    color:['#14a866','#999','#d44545'],
    series:[{type:'pie',radius:['45%','70%'],center:['50%','45%'],
      data:data.value.chemotherapies,label:{formatter:'{b}\n{d}%'}}]
  }); charts.push(ch3)

  const ch4 = echarts.init(c4.value)
  ch4.setOption({
    tooltip:{trigger:'item'},
    legend:{type:'scroll',bottom:0},
    color: palette,
    series:[{type:'pie',radius:['25%','70%'],center:['50%','45%'],roseType:'area',
      data:data.value.grades || [],label:{fontSize:11}}]
  }); charts.push(ch4)

  const ch5 = echarts.init(c5.value)
  ch5.setOption({
    tooltip:{trigger:'axis'},
    grid:{left:50,right:20,top:30,bottom:60,containLabel:true},
    xAxis:{type:'category',data:data.value.ajcc.map(a=>a.name),axisLabel:{rotate:30,fontSize:10}},
    yAxis:{type:'value'},
    series:[{type:'bar',data:data.value.ajcc.map(a=>a.value),
      itemStyle:{color:new echarts.graphic.LinearGradient(0,0,0,1,[{offset:0,color:'#9254de'},{offset:1,color:'#531dab'}]),borderRadius:[4,4,0,0]}}]
  }); charts.push(ch5)

  const ch6 = echarts.init(c6.value)
  const histos = data.value.histologies || []
  ch6.setOption({
    tooltip:{trigger:'axis'},
    grid:{left:80,right:30,top:10,bottom:30,containLabel:true},
    xAxis:{type:'value'},
    yAxis:{type:'category',inverse:true,data:histos.map(h=>h.name),axisLabel:{width:120,overflow:'truncate'}},
    series:[{type:'bar',data:histos.map(h=>h.value),
      itemStyle:{color:new echarts.graphic.LinearGradient(0,0,1,0,[{offset:0,color:'#13c2c2'},{offset:1,color:'#9254de'}]),borderRadius:[0,4,4,0]},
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
.kpi-2 { border-color:#0fb8a3; } .kpi-2 .kpi-icon { background:rgba(15,184,163,0.1); color:#0fb8a3; }
.kpi-3 { border-color:#d99a23; } .kpi-3 .kpi-icon { background:rgba(217,154,35,0.1); color:#d99a23; }
.kpi-4 { border-color:#9254de; } .kpi-4 .kpi-icon { background:rgba(146,84,222,0.1); color:#9254de; }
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
