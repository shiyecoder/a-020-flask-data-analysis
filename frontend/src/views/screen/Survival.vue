<template>
  <div class="screen-page">
    <header class="screen-header">
      <div class="left-deco"><div class="dot"></div><span>{{ now }}</span></div>
      <h1 class="title">癌症患者生存分析大屏</h1>
      <div class="right-deco"><el-icon><TrendCharts /></el-icon><span>样本：{{ data?.cards?.total?.toLocaleString() || 0 }}</span></div>
    </header>

    <section class="kpi-row">
      <div class="kpi"><div class="kpi-icon" style="background:linear-gradient(135deg,#5b8def,#1d39c4)"><el-icon :size="22"><User /></el-icon></div>
        <div class="kpi-body"><div class="kpi-num">{{ data?.cards?.total?.toLocaleString() || 0 }}</div><div class="kpi-label">研究样本数</div></div></div>
      <div class="kpi"><div class="kpi-icon" style="background:linear-gradient(135deg,#73d13d,#389e0d)"><el-icon :size="22"><CircleCheck /></el-icon></div>
        <div class="kpi-body"><div class="kpi-num">{{ data?.cards?.alive?.toLocaleString() || 0 }}</div><div class="kpi-label">存活</div></div></div>
      <div class="kpi"><div class="kpi-icon" style="background:linear-gradient(135deg,#ff7a45,#d4380d)"><el-icon :size="22"><WarnTriangleFilled /></el-icon></div>
        <div class="kpi-body"><div class="kpi-num">{{ data?.cards?.dead?.toLocaleString() || 0 }}</div><div class="kpi-label">死亡</div></div></div>
      <div class="kpi"><div class="kpi-icon" style="background:linear-gradient(135deg,#36cfc9,#08979c)"><el-icon :size="22"><Histogram /></el-icon></div>
        <div class="kpi-body"><div class="kpi-num">{{ data?.cards?.rate || 0 }}%</div><div class="kpi-label">总体存活率</div></div></div>
    </section>

    <section class="grid">
      <div class="panel"><div class="panel-title">生存曲线 (Kaplan-Meier)</div><div ref="c1" class="chart"></div></div>
      <div class="panel"><div class="panel-title">分期生存率</div><div ref="c2" class="chart"></div></div>
      <div class="panel"><div class="panel-title">生存月数分布</div><div ref="c3" class="chart"></div></div>
      <div class="panel"><div class="panel-title">年龄段存活率</div><div ref="c4" class="chart"></div></div>
      <div class="panel"><div class="panel-title">性别存活对比</div><div ref="c5" class="chart"></div></div>
      <div class="panel"><div class="panel-title">死亡者原发部位 TOP10</div><div ref="c6" class="chart"></div></div>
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
  const res = await api.get('/analysis/screen/survival')
  data.value = res.data
  await nextTick()
  render()
}

function panelOpts(){
  return {
    backgroundColor: 'transparent',
    textStyle: { color: '#cfd8e3' },
    grid: { top: 30, left: 50, right: 20, bottom: 35 },
    tooltip: { trigger:'axis', backgroundColor:'rgba(15,37,72,0.9)', borderColor:'#2a4d80', textStyle:{color:'#fff'} }
  }
}

function render(){
  charts.forEach(c=>c.dispose()); charts=[]
  // 1 KM
  const ch1 = echarts.init(c1.value)
  ch1.setOption({
    ...panelOpts(),
    xAxis:{ type:'value', name:'月份', nameTextStyle:{color:'#8aa9d6'}, axisLine:{lineStyle:{color:'#2a4d80'}}, splitLine:{lineStyle:{color:'rgba(255,255,255,0.06)'}} },
    yAxis:{ type:'value', min:0, max:1, name:'生存率', nameTextStyle:{color:'#8aa9d6'}, axisLine:{lineStyle:{color:'#2a4d80'}}, splitLine:{lineStyle:{color:'rgba(255,255,255,0.06)'}} },
    series:[{ type:'line', step:'end', symbol:'none', data: data.value.km.map(p=>[p.month,p.rate]),
      lineStyle:{ width:3, color:'#36cfc9' },
      areaStyle:{ color: new echarts.graphic.LinearGradient(0,0,0,1,[{offset:0,color:'rgba(54,207,201,0.5)'},{offset:1,color:'rgba(54,207,201,0)'}]) }
    }]
  })
  charts.push(ch1)

  // 2 分期生存率
  const ch2 = echarts.init(c2.value)
  ch2.setOption({
    ...panelOpts(),
    xAxis:{ type:'category', data: data.value.stageRate.map(s=>s.name), axisLabel:{color:'#cfd8e3',rotate:20,fontSize:10}, axisLine:{lineStyle:{color:'#2a4d80'}} },
    yAxis:{ type:'value', max:100, axisLine:{lineStyle:{color:'#2a4d80'}}, splitLine:{lineStyle:{color:'rgba(255,255,255,0.06)'}} },
    series:[{ type:'bar', data: data.value.stageRate.map(s=>s.rate),
      itemStyle:{ color: new echarts.graphic.LinearGradient(0,0,0,1,[{offset:0,color:'#73d13d'},{offset:1,color:'#237804'}]), borderRadius:[4,4,0,0] },
      label:{ show:true, position:'top', color:'#fff', formatter:'{c}%' }
    }]
  })
  charts.push(ch2)

  // 3 生存月数分布
  const ch3 = echarts.init(c3.value)
  ch3.setOption({
    ...panelOpts(),
    xAxis:{ type:'category', data: data.value.survLabels, axisLabel:{color:'#cfd8e3',rotate:30,fontSize:10}, axisLine:{lineStyle:{color:'#2a4d80'}} },
    yAxis:{ type:'value', axisLine:{lineStyle:{color:'#2a4d80'}}, splitLine:{lineStyle:{color:'rgba(255,255,255,0.06)'}} },
    series:[{ type:'bar', data: data.value.survDist,
      itemStyle:{ color: new echarts.graphic.LinearGradient(0,0,0,1,[{offset:0,color:'#5b8def'},{offset:1,color:'#1d39c4'}]), borderRadius:[4,4,0,0] }
    }]
  })
  charts.push(ch3)

  // 4 年龄段存活率
  const ch4 = echarts.init(c4.value)
  ch4.setOption({
    ...panelOpts(),
    xAxis:{ type:'category', data: data.value.ageRate.map(a=>a.name), axisLabel:{color:'#cfd8e3',rotate:30,fontSize:9}, axisLine:{lineStyle:{color:'#2a4d80'}} },
    yAxis:{ type:'value', max:100, axisLine:{lineStyle:{color:'#2a4d80'}}, splitLine:{lineStyle:{color:'rgba(255,255,255,0.06)'}} },
    series:[{ type:'line', data: data.value.ageRate.map(a=>a.rate), smooth:true, symbol:'circle', symbolSize:8,
      itemStyle:{color:'#ffc53d'}, lineStyle:{width:3,color:'#ffc53d'},
      areaStyle:{ color: new echarts.graphic.LinearGradient(0,0,0,1,[{offset:0,color:'rgba(255,197,61,0.5)'},{offset:1,color:'rgba(255,197,61,0)'}]) }
    }]
  })
  charts.push(ch4)

  // 5 性别对比
  const ch5 = echarts.init(c5.value)
  ch5.setOption({
    ...panelOpts(),
    legend:{ top:0, textStyle:{color:'#cfd8e3'} },
    xAxis:{ type:'category', data: data.value.sexRate.map(s=>s.name), axisLine:{lineStyle:{color:'#2a4d80'}} },
    yAxis:{ type:'value', axisLine:{lineStyle:{color:'#2a4d80'}}, splitLine:{lineStyle:{color:'rgba(255,255,255,0.06)'}} },
    series:[
      { name:'存活', type:'bar', stack:'a', data: data.value.sexRate.map(s=>s.alive), itemStyle:{ color:'#73d13d', borderRadius:[0,0,0,0] } },
      { name:'死亡', type:'bar', stack:'a', data: data.value.sexRate.map(s=>s.dead), itemStyle:{ color:'#ff7a45' } }
    ]
  })
  charts.push(ch5)

  // 6 死亡者原发部位 TOP10
  const ch6 = echarts.init(c6.value)
  ch6.setOption({
    ...panelOpts(),
    grid:{ top:10, left:140, right:30, bottom:10 },
    xAxis:{ type:'value', axisLine:{lineStyle:{color:'#2a4d80'}}, splitLine:{lineStyle:{color:'rgba(255,255,255,0.06)'}} },
    yAxis:{ type:'category', inverse:true, data: data.value.cods.map(c=>c.name), axisLabel:{width:130,overflow:'truncate',color:'#cfd8e3'}, axisLine:{lineStyle:{color:'#2a4d80'}} },
    series:[{ type:'bar', data: data.value.cods.map(c=>c.value),
      itemStyle:{ color: new echarts.graphic.LinearGradient(0,0,1,0,[{offset:0,color:'#ff7a45'},{offset:1,color:'#a8071a'}]), borderRadius:[0,4,4,0] },
      label:{ show:true, position:'right', color:'#fff' }
    }]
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
.screen-page {
  width:100vw;height:100vh;padding:16px 24px 20px;
  background: radial-gradient(ellipse at top, #143a6d 0%, #0a1d3a 60%, #050f24 100%);
  color:#fff;overflow:hidden;box-sizing:border-box;display:flex;flex-direction:column;
}
.screen-header { display:flex;align-items:center;justify-content:space-between;height:50px;margin-bottom:12px; }
.title { font-size:28px;font-weight:700;letter-spacing:4px;margin:0;
  background: linear-gradient(90deg,#73d13d,#36cfc9,#73d13d);
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;
  text-shadow: 0 0 20px rgba(54,207,201,0.3);}
.left-deco, .right-deco { display:flex;align-items:center;gap:8px;color:#8aa9d6;font-size:13px;min-width:240px; }
.left-deco .dot { width:8px;height:8px;border-radius:50%;background:#36cfc9;box-shadow:0 0 8px #36cfc9;animation:pulse 1.4s infinite; }
.right-deco { justify-content:flex-end; }
@keyframes pulse { 50% { opacity:0.4; } }
.kpi-row { display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-bottom:12px; }
.kpi { height:78px;padding:12px 16px;border-radius:6px;
  background: linear-gradient(135deg,rgba(20,58,109,0.7),rgba(15,37,72,0.7));
  border: 1px solid rgba(54,207,201,0.25);
  display:flex;align-items:center;gap:12px;
  box-shadow: inset 0 0 30px rgba(54,207,201,0.05); }
.kpi-icon { width:48px;height:48px;border-radius:8px;display:flex;align-items:center;justify-content:center;color:#fff; }
.kpi-num { font-size:26px;font-weight:700;line-height:1; }
.kpi-label { font-size:12px;color:#8aa9d6;margin-top:6px; }
.grid { flex:1;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(2,1fr);gap:14px;min-height:0; }
.panel { background: linear-gradient(135deg,rgba(20,58,109,0.5),rgba(15,37,72,0.5));
  border: 1px solid rgba(54,207,201,0.2);border-radius:6px;padding:8px 12px 12px;
  display:flex;flex-direction:column;min-height:0;position:relative;overflow:hidden; }
.panel::before, .panel::after { content:'';position:absolute;width:16px;height:16px;border:2px solid #36cfc9; }
.panel::before { top:-1px;left:-1px;border-right:none;border-bottom:none; }
.panel::after { bottom:-1px;right:-1px;border-left:none;border-top:none; }
.panel-title { height:28px;font-size:13px;font-weight:600;color:#cfd8e3;padding-left:8px;border-left:3px solid #36cfc9;line-height:22px;letter-spacing:1px; }
.chart { flex:1;min-height:0; }
</style>
