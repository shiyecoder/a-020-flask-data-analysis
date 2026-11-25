<template>
  <div class="screen-page">
    <header class="screen-header">
      <div class="left-deco"><div class="dot"></div><span>{{ now }}</span></div>
      <h1 class="title">癌症患者诊疗分析大屏</h1>
      <div class="right-deco"><el-icon><DataAnalysis /></el-icon><span>样本：{{ data?.cards?.total?.toLocaleString() || 0 }}</span></div>
    </header>

    <section class="kpi-row">
      <div class="kpi"><div class="kpi-icon" style="background:linear-gradient(135deg,#5b8def,#1d39c4)"><el-icon :size="22"><User /></el-icon></div>
        <div class="kpi-body"><div class="kpi-num">{{ data?.cards?.total?.toLocaleString() || 0 }}</div><div class="kpi-label">患者总数</div></div></div>
      <div class="kpi"><div class="kpi-icon" style="background:linear-gradient(135deg,#36cfc9,#08979c)"><el-icon :size="22"><Cpu /></el-icon></div>
        <div class="kpi-body"><div class="kpi-num">{{ data?.cards?.surgery?.toLocaleString() || 0 }}</div><div class="kpi-label">已手术 ({{ data?.cards?.surgRate || 0 }}%)</div></div></div>
      <div class="kpi"><div class="kpi-icon" style="background:linear-gradient(135deg,#ffc53d,#d48806)"><el-icon :size="22"><MagicStick /></el-icon></div>
        <div class="kpi-body"><div class="kpi-num">{{ data?.cards?.radiation?.toLocaleString() || 0 }}</div><div class="kpi-label">放疗 ({{ data?.cards?.radRate || 0 }}%)</div></div></div>
      <div class="kpi"><div class="kpi-icon" style="background:linear-gradient(135deg,#9254de,#531dab)"><el-icon :size="22"><Promotion /></el-icon></div>
        <div class="kpi-body"><div class="kpi-num">{{ data?.cards?.chemo?.toLocaleString() || 0 }}</div><div class="kpi-label">化疗 ({{ data?.cards?.chemoRate || 0 }}%)</div></div></div>
    </section>

    <section class="grid">
      <div class="panel"><div class="panel-title">手术方式 TOP10</div><div ref="c1" class="chart"></div></div>
      <div class="panel"><div class="panel-title">放疗方式分布</div><div ref="c2" class="chart"></div></div>
      <div class="panel"><div class="panel-title">化疗情况</div><div ref="c3" class="chart"></div></div>
      <div class="panel"><div class="panel-title">分化等级分布</div><div ref="c4" class="chart"></div></div>
      <div class="panel"><div class="panel-title">AJCC 分期分布</div><div ref="c5" class="chart"></div></div>
      <div class="panel"><div class="panel-title">组织学类型 TOP10</div><div ref="c6" class="chart"></div></div>
    </section>
  </div>
</template>

<script setup>
import { onMounted, onUnmounted, ref, nextTick } from 'vue'
import * as echarts from 'echarts'
import dayjs from 'dayjs'
import api from '@/utils/request'

const data = ref(null)
const now = ref('')
const c1=ref(null), c2=ref(null), c3=ref(null), c4=ref(null), c5=ref(null), c6=ref(null)
let charts = []
let timer=null, clockTimer=null

function tick(){ now.value = dayjs().format('YYYY-MM-DD HH:mm:ss') }
async function load(){
  const res = await api.get('/analysis/screen/treatment')
  data.value = res.data
  await nextTick()
  render()
}

const palette = ['#36cfc9','#5b8def','#ffc53d','#ff7a45','#73d13d','#9254de','#f759ab','#13c2c2','#fa8c16','#a0d911']
function panelOpts(){
  return { backgroundColor:'transparent', textStyle:{color:'#cfd8e3'}, grid:{top:30,left:50,right:20,bottom:40,containLabel:true}, tooltip:{trigger:'axis',backgroundColor:'rgba(15,37,72,0.9)',borderColor:'#2a4d80',textStyle:{color:'#fff'}} }
}

function render(){
  charts.forEach(c=>c.dispose()); charts=[]

  // 1 手术 TOP10 横向
  const ch1 = echarts.init(c1.value)
  ch1.setOption({
    ...panelOpts(),
    grid:{top:10,left:140,right:30,bottom:20,containLabel:true},
    xAxis:{type:'value',axisLine:{lineStyle:{color:'#2a4d80'}},splitLine:{lineStyle:{color:'rgba(255,255,255,0.06)'}}},
    yAxis:{type:'category',inverse:true,data:data.value.surgeries.map(s=>s.name),axisLabel:{width:130,overflow:'truncate',color:'#cfd8e3'},axisLine:{lineStyle:{color:'#2a4d80'}}},
    series:[{type:'bar',data:data.value.surgeries.map(s=>s.value),
      itemStyle:{color: new echarts.graphic.LinearGradient(0,0,1,0,[{offset:0,color:'#36cfc9'},{offset:1,color:'#1890ff'}]),borderRadius:[0,4,4,0]},
      label:{show:true,position:'right',color:'#fff'}}]
  })
  charts.push(ch1)

  // 2 放疗 - 条形
  const ch2 = echarts.init(c2.value)
  ch2.setOption({
    ...panelOpts(),
    grid:{top:10,left:140,right:30,bottom:20,containLabel:true},
    xAxis:{type:'value',axisLine:{lineStyle:{color:'#2a4d80'}},splitLine:{lineStyle:{color:'rgba(255,255,255,0.06)'}}},
    yAxis:{type:'category',inverse:true,data:data.value.radiations.map(r=>r.name),axisLabel:{width:130,overflow:'truncate',color:'#cfd8e3'},axisLine:{lineStyle:{color:'#2a4d80'}}},
    series:[{type:'bar',data:data.value.radiations.map(r=>r.value),
      itemStyle:{color: new echarts.graphic.LinearGradient(0,0,1,0,[{offset:0,color:'#ffc53d'},{offset:1,color:'#d4380d'}]),borderRadius:[0,4,4,0]},
      label:{show:true,position:'right',color:'#fff'}}]
  })
  charts.push(ch2)

  // 3 化疗 饼图
  const ch3 = echarts.init(c3.value)
  ch3.setOption({
    backgroundColor:'transparent',tooltip:{trigger:'item'},
    legend:{bottom:8,textStyle:{color:'#cfd8e3'}},
    color:['#73d13d','#999','#ff7a45'],
    series:[{type:'pie',radius:['42%','65%'],center:['50%','42%'],
      data:data.value.chemotherapies,label:{color:'#cfd8e3',formatter:'{b}\n{d}%'},
      itemStyle:{borderColor:'#0a1d3a',borderWidth:2}}]
  })
  charts.push(ch3)

  // 4 分化等级 玫瑰图
  const ch4 = echarts.init(c4.value)
  ch4.setOption({
    backgroundColor:'transparent',tooltip:{trigger:'item'},
    legend:{type:'scroll',bottom:8,textStyle:{color:'#cfd8e3',fontSize:10}},
    color: palette,
    series:[{type:'pie',radius:['22%','62%'],center:['50%','42%'],roseType:'area',
      data:data.value.grades,label:{color:'#cfd8e3',fontSize:10},
      itemStyle:{borderColor:'#0a1d3a',borderWidth:2}}]
  })
  charts.push(ch4)

  // 5 AJCC 分期
  const ch5 = echarts.init(c5.value)
  ch5.setOption({
    ...panelOpts(),
    grid:{top:20,left:50,right:20,bottom:40,containLabel:true},
    xAxis:{type:'category',data:data.value.ajcc.map(a=>a.name),axisLabel:{rotate:30,color:'#cfd8e3',fontSize:10},axisLine:{lineStyle:{color:'#2a4d80'}}},
    yAxis:{type:'value',axisLine:{lineStyle:{color:'#2a4d80'}},splitLine:{lineStyle:{color:'rgba(255,255,255,0.06)'}}},
    series:[{type:'bar',data:data.value.ajcc.map(a=>a.value),
      itemStyle:{color: new echarts.graphic.LinearGradient(0,0,0,1,[{offset:0,color:'#9254de'},{offset:1,color:'#531dab'}]),borderRadius:[4,4,0,0]}}]
  })
  charts.push(ch5)

  // 6 组织学类型 TOP10 横向柱
  const ch6 = echarts.init(c6.value)
  ch6.setOption({
    ...panelOpts(),
    grid:{top:10,left:80,right:30,bottom:20,containLabel:true},
    xAxis:{type:'value',axisLine:{lineStyle:{color:'#2a4d80'}},splitLine:{lineStyle:{color:'rgba(255,255,255,0.06)'}}},
    yAxis:{type:'category',inverse:true,data:data.value.histologies.map(h=>h.name),axisLabel:{color:'#cfd8e3'},axisLine:{lineStyle:{color:'#2a4d80'}}},
    series:[{type:'bar',data:data.value.histologies.map(h=>h.value),
      itemStyle:{color: new echarts.graphic.LinearGradient(0,0,1,0,[{offset:0,color:'#13c2c2'},{offset:1,color:'#9254de'}]),borderRadius:[0,4,4,0]},
      label:{show:true,position:'right',color:'#fff'}}]
  })
  charts.push(ch6)
}
function onResize(){ charts.forEach(c=>c.resize()) }
onMounted(()=>{
  tick(); clockTimer=setInterval(tick,1000)
  load(); timer=setInterval(load,60000)
  window.addEventListener('resize',onResize)
})
onUnmounted(()=>{
  clearInterval(timer); clearInterval(clockTimer)
  window.removeEventListener('resize',onResize)
  charts.forEach(c=>c.dispose())
})
</script>

<style scoped>
.screen-page { width:100vw;height:100vh;padding:16px 24px 20px;
  background: radial-gradient(ellipse at top, #143a6d 0%, #0a1d3a 60%, #050f24 100%);
  color:#fff;overflow:hidden;box-sizing:border-box;display:flex;flex-direction:column; }
.screen-header { display:flex;align-items:center;justify-content:space-between;height:50px;margin-bottom:12px; }
.title { font-size:28px;font-weight:700;letter-spacing:4px;margin:0;
  background: linear-gradient(90deg,#9254de,#36cfc9,#9254de);
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;
  text-shadow: 0 0 20px rgba(146,84,222,0.3);}
.left-deco, .right-deco { display:flex;align-items:center;gap:8px;color:#8aa9d6;font-size:13px;min-width:240px; }
.left-deco .dot { width:8px;height:8px;border-radius:50%;background:#9254de;box-shadow:0 0 8px #9254de;animation:pulse 1.4s infinite; }
.right-deco { justify-content:flex-end; }
@keyframes pulse { 50% { opacity:0.4; } }
.kpi-row { display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-bottom:12px; }
.kpi { height:78px;padding:12px 16px;border-radius:6px;
  background: linear-gradient(135deg,rgba(20,58,109,0.7),rgba(15,37,72,0.7));
  border: 1px solid rgba(146,84,222,0.25);
  display:flex;align-items:center;gap:12px; }
.kpi-icon { width:48px;height:48px;border-radius:8px;display:flex;align-items:center;justify-content:center;color:#fff; }
.kpi-num { font-size:24px;font-weight:700;line-height:1; }
.kpi-label { font-size:12px;color:#8aa9d6;margin-top:6px; }
.grid { flex:1;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(2,1fr);gap:14px;min-height:0; }
.panel { background: linear-gradient(135deg,rgba(20,58,109,0.5),rgba(15,37,72,0.5));
  border: 1px solid rgba(146,84,222,0.2);border-radius:6px;padding:8px 12px 20px;
  display:flex;flex-direction:column;min-height:0;position:relative;overflow:hidden; }
.panel::before, .panel::after { content:'';position:absolute;width:16px;height:16px;border:2px solid #9254de; }
.panel::before { top:-1px;left:-1px;border-right:none;border-bottom:none; }
.panel::after { bottom:-1px;right:-1px;border-left:none;border-top:none; }
.panel-title { height:28px;font-size:13px;font-weight:600;color:#cfd8e3;padding-left:8px;border-left:3px solid #9254de;line-height:22px;letter-spacing:1px; }
.chart { flex:1;min-height:0; }
</style>
