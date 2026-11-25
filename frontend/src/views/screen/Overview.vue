<template>
  <div class="screen-page">
    <!-- 顶部 -->
    <header class="screen-header">
      <div class="left-deco">
        <div class="dot"></div>
        <span>{{ now }}</span>
      </div>
      <h1 class="title">癌症数据综合分析大屏</h1>
      <div class="right-deco">
        <el-icon><Monitor /></el-icon>
        <span>实时数据 · {{ data?.cards?.total?.toLocaleString() || 0 }} 条记录</span>
      </div>
    </header>

    <!-- 5 个核心 KPI -->
    <section class="kpi-row">
      <div class="kpi" v-for="k in kpis" :key="k.label">
        <div class="kpi-icon" :style="{ background: k.color }">
          <el-icon :size="22"><component :is="k.icon" /></el-icon>
        </div>
        <div class="kpi-body">
          <div class="kpi-num">{{ k.value }}</div>
          <div class="kpi-label">{{ k.label }}</div>
        </div>
      </div>
    </section>

    <!-- 主体 3x3 -->
    <section class="grid">
      <div class="panel">
        <div class="panel-title">原发部位 TOP10</div>
        <div ref="c1" class="chart"></div>
      </div>
      <div class="panel">
        <div class="panel-title">年度新增趋势</div>
        <div ref="c2" class="chart"></div>
      </div>
      <div class="panel">
        <div class="panel-title">性别分布</div>
        <div ref="c3" class="chart"></div>
      </div>
      <div class="panel">
        <div class="panel-title">年龄段分布</div>
        <div ref="c4" class="chart"></div>
      </div>
      <div class="panel">
        <div class="panel-title">种族分布</div>
        <div ref="c5" class="chart"></div>
      </div>
      <div class="panel">
        <div class="panel-title">生存状态</div>
        <div ref="c6" class="chart"></div>
      </div>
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
let timer = null, clockTimer = null

const kpis = ref([])

const palette = ['#36cfc9','#5b8def','#ffc53d','#ff7a45','#73d13d','#9254de','#f759ab','#13c2c2']

function tick() { now.value = dayjs().format('YYYY-MM-DD HH:mm:ss') }

async function load() {
  const res = await api.get('/analysis/screen/overview')
  data.value = res.data
  kpis.value = [
    { label: '患者总数', value: res.data.cards.total.toLocaleString(), color: 'linear-gradient(135deg,#36cfc9,#1890ff)', icon: 'User' },
    { label: '存活人数', value: res.data.cards.alive.toLocaleString(), color: 'linear-gradient(135deg,#73d13d,#389e0d)', icon: 'CircleCheck' },
    { label: '死亡人数', value: res.data.cards.dead.toLocaleString(), color: 'linear-gradient(135deg,#ff7a45,#d4380d)', icon: 'WarnTriangleFilled' },
    { label: '部位种类', value: res.data.cards.sites, color: 'linear-gradient(135deg,#9254de,#531dab)', icon: 'PieChart' },
    { label: '平均生存月', value: res.data.cards.avgSurv, color: 'linear-gradient(135deg,#ffc53d,#d48806)', icon: 'Clock' },
  ]
  await nextTick()
  render()
}

function panelOpts() {
  return {
    backgroundColor: 'transparent',
    textStyle: { color: '#cfd8e3' },
    grid: { top: 30, left: 50, right: 20, bottom: 30 },
    tooltip: { trigger: 'axis', backgroundColor: 'rgba(15,37,72,0.9)', borderColor: '#2a4d80', textStyle: { color: '#fff' } }
  }
}

function render() {
  charts.forEach(c => c.dispose())
  charts = []

  // 1 原发部位 TOP10 横向柱
  const ch1 = echarts.init(c1.value)
  ch1.setOption({
    ...panelOpts(),
    grid: { top: 20, left: 130, right: 30, bottom: 20 },
    xAxis: { type: 'value', axisLine: { lineStyle: { color: '#2a4d80' } }, splitLine: { lineStyle: { color: 'rgba(255,255,255,0.06)' } } },
    yAxis: { type: 'category', inverse: true, data: data.value.topSites.map(s=>s.name), axisLine:{lineStyle:{color:'#2a4d80'}}, axisLabel:{ width:120, overflow:'truncate'} },
    series: [{ type: 'bar', data: data.value.topSites.map(s=>s.value),
      itemStyle: { color: new echarts.graphic.LinearGradient(0,0,1,0,[{offset:0,color:'#36cfc9'},{offset:1,color:'#1890ff'}]), borderRadius: [0,4,4,0] },
      label: { show: true, position: 'right', color: '#fff' }
    }]
  })
  charts.push(ch1)

  // 2 年度趋势
  const ch2 = echarts.init(c2.value)
  ch2.setOption({
    ...panelOpts(),
    xAxis: { type: 'category', data: data.value.years.map(y=>y.year), axisLine:{lineStyle:{color:'#2a4d80'}} },
    yAxis: { type: 'value', axisLine:{lineStyle:{color:'#2a4d80'}}, splitLine:{lineStyle:{color:'rgba(255,255,255,0.06)'}} },
    series: [{ type: 'line', data: data.value.years.map(y=>y.count), smooth:true, symbol:'circle',
      itemStyle:{ color:'#36cfc9' }, lineStyle:{ width:3, color:'#36cfc9' },
      areaStyle: { color: new echarts.graphic.LinearGradient(0,0,0,1,[{offset:0,color:'rgba(54,207,201,0.6)'},{offset:1,color:'rgba(54,207,201,0)'}]) }
    }]
  })
  charts.push(ch2)

  // 3 性别 - 玫瑰图
  const ch3 = echarts.init(c3.value)
  ch3.setOption({
    backgroundColor: 'transparent',
    tooltip: { trigger: 'item' },
    legend: { bottom: 0, textStyle: { color: '#cfd8e3' } },
    color: ['#5b8def', '#f759ab', '#9254de'],
    series: [{
      type: 'pie', radius: ['40%','70%'], center: ['50%','45%'],
      roseType: 'radius',
      data: data.value.sexes.map(s=>({name:s.name,value:s.value})),
      label: { color: '#cfd8e3' },
      itemStyle: { borderColor: '#0a1d3a', borderWidth: 2 }
    }]
  })
  charts.push(ch3)

  // 4 年龄
  const ch4 = echarts.init(c4.value)
  ch4.setOption({
    ...panelOpts(),
    grid: { top: 20, left: 50, right: 20, bottom: 60 },
    xAxis: { type: 'category', data: data.value.ages.map(a=>a.name), axisLabel:{rotate:30,color:'#cfd8e3',fontSize:10}, axisLine:{lineStyle:{color:'#2a4d80'}} },
    yAxis: { type: 'value', axisLine:{lineStyle:{color:'#2a4d80'}}, splitLine:{lineStyle:{color:'rgba(255,255,255,0.06)'}} },
    series: [{ type: 'bar', data: data.value.ages.map(a=>a.value),
      itemStyle:{ color: new echarts.graphic.LinearGradient(0,0,0,1,[{offset:0,color:'#ffc53d'},{offset:1,color:'#d48806'}]), borderRadius: [4,4,0,0] }
    }]
  })
  charts.push(ch4)

  // 5 种族 饼图
  const ch5 = echarts.init(c5.value)
  ch5.setOption({
    backgroundColor: 'transparent',
    tooltip: { trigger: 'item' },
    legend: { type: 'scroll', bottom: 0, textStyle: { color: '#cfd8e3', fontSize: 10 } },
    color: palette,
    series: [{
      type: 'pie', radius: ['35%','65%'], center: ['50%','45%'],
      data: data.value.races, label: { color: '#cfd8e3', fontSize: 10 },
      itemStyle: { borderColor: '#0a1d3a', borderWidth: 2 }
    }]
  })
  charts.push(ch5)

  // 6 生存状态
  const ch6 = echarts.init(c6.value)
  ch6.setOption({
    backgroundColor: 'transparent',
    tooltip: { trigger: 'item' },
    legend: { bottom: 0, textStyle: { color: '#cfd8e3' } },
    color: ['#73d13d','#ff7a45','#999'],
    series: [{
      type: 'pie', radius: ['50%','75%'], center: ['50%','45%'],
      data: data.value.vitals,
      label: { color: '#cfd8e3', formatter: '{b}\n{d}%' },
      itemStyle: { borderColor: '#0a1d3a', borderWidth: 2 }
    }]
  })
  charts.push(ch6)
}

function onResize() { charts.forEach(c=>c.resize()) }

onMounted(() => {
  tick(); clockTimer = setInterval(tick, 1000)
  load()
  timer = setInterval(load, 60000)
  window.addEventListener('resize', onResize)
})
onUnmounted(() => {
  clearInterval(timer); clearInterval(clockTimer)
  window.removeEventListener('resize', onResize)
  charts.forEach(c=>c.dispose())
})
</script>

<style scoped>
.screen-page {
  width: 100vw; height: 100vh; padding: 16px 24px 20px;
  background: radial-gradient(ellipse at top, #143a6d 0%, #0a1d3a 60%, #050f24 100%);
  color: #fff; overflow: hidden; box-sizing: border-box;
  display: flex; flex-direction: column;
}
.screen-header {
  display: flex; align-items: center; justify-content: space-between;
  height: 50px; margin-bottom: 12px;
}
.title {
  font-size: 28px; font-weight: 700; letter-spacing: 4px; margin: 0;
  background: linear-gradient(90deg, #36cfc9, #5b8def, #36cfc9);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  text-shadow: 0 0 20px rgba(54, 207, 201, 0.3);
}
.left-deco, .right-deco {
  display: flex; align-items: center; gap: 8px;
  color: #8aa9d6; font-size: 13px; min-width: 240px;
}
.left-deco .dot { width: 8px; height: 8px; border-radius: 50%; background: #36cfc9; box-shadow: 0 0 8px #36cfc9; animation: pulse 1.4s infinite; }
.right-deco { justify-content: flex-end; }
@keyframes pulse { 50% { opacity: 0.4; } }

.kpi-row { display: grid; grid-template-columns: repeat(5, 1fr); gap: 14px; margin-bottom: 12px; }
.kpi {
  height: 78px; padding: 12px 16px; border-radius: 6px;
  background: linear-gradient(135deg, rgba(20,58,109,0.7), rgba(15,37,72,0.7));
  border: 1px solid rgba(54,207,201,0.25);
  display: flex; align-items: center; gap: 12px;
  box-shadow: inset 0 0 30px rgba(54,207,201,0.05);
}
.kpi-icon { width: 48px; height: 48px; border-radius: 8px; display:flex; align-items:center; justify-content:center; color:#fff; }
.kpi-num { font-size: 26px; font-weight: 700; line-height: 1; font-family: 'DIN', monospace; }
.kpi-label { font-size: 12px; color: #8aa9d6; margin-top: 6px; }

.grid { flex: 1; display: grid; grid-template-columns: repeat(3, 1fr); grid-template-rows: repeat(2, 1fr); gap: 14px; min-height: 0; }
.panel {
  background: linear-gradient(135deg, rgba(20,58,109,0.5), rgba(15,37,72,0.5));
  border: 1px solid rgba(54,207,201,0.2);
  border-radius: 6px; padding: 8px 12px 12px;
  display: flex; flex-direction: column; min-height: 0;
  position: relative; overflow: hidden;
}
.panel::before, .panel::after {
  content: ''; position: absolute; width: 16px; height: 16px;
  border: 2px solid #36cfc9;
}
.panel::before { top: -1px; left: -1px; border-right: none; border-bottom: none; }
.panel::after { bottom: -1px; right: -1px; border-left: none; border-top: none; }
.panel-title {
  height: 28px; font-size: 13px; font-weight: 600; color: #cfd8e3;
  padding-left: 8px; border-left: 3px solid #36cfc9; line-height: 22px;
  letter-spacing: 1px;
}
.chart { flex: 1; min-height: 0; }
</style>
