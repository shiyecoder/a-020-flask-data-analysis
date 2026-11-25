<template>
  <div class="dashboard">
    <!-- 顶部统计卡片 -->
    <div class="stat-row">
      <div class="stat-card">
        <div class="stat-icon" style="background:#1e63b81a;color:#1e63b8;"><el-icon><User/></el-icon></div>
        <div class="stat-info">
          <div class="stat-num">{{ data.cards?.total || 0 }}</div>
          <div class="stat-label">总病例数</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon" style="background:#14a8661a;color:#14a866;"><el-icon><CircleCheck/></el-icon></div>
        <div class="stat-info">
          <div class="stat-num">{{ data.cards?.alive || 0 }}</div>
          <div class="stat-label">存活病例</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon" style="background:#d445451a;color:#d44545;"><el-icon><Warning/></el-icon></div>
        <div class="stat-info">
          <div class="stat-num">{{ data.cards?.dead || 0 }}</div>
          <div class="stat-label">死亡病例</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon" style="background:#0fb8a31a;color:#0fb8a3;"><el-icon><Calendar/></el-icon></div>
        <div class="stat-info">
          <div class="stat-num">{{ data.cards?.years || 0 }}</div>
          <div class="stat-label">覆盖年份</div>
        </div>
      </div>
    </div>

    <!-- 6个图表 -->
    <div class="chart-grid">
      <div class="chart-card"><div class="card-title">癌症原发部位 TOP10</div><div ref="c1" class="chart"></div></div>
      <div class="chart-card"><div class="card-title">年度新增病例趋势</div><div ref="c2" class="chart"></div></div>
      <div class="chart-card"><div class="card-title">性别分布</div><div ref="c3" class="chart"></div></div>
      <div class="chart-card"><div class="card-title">年龄段分布</div><div ref="c4" class="chart"></div></div>
      <div class="chart-card"><div class="card-title">生存状态分布</div><div ref="c5" class="chart"></div></div>
      <div class="chart-card"><div class="card-title">种族分布</div><div ref="c6" class="chart"></div></div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, reactive, nextTick } from 'vue'
import * as echarts from 'echarts'
import { apiDashboard } from '@/api'

const data = reactive({})
const c1 = ref(); const c2 = ref(); const c3 = ref()
const c4 = ref(); const c5 = ref(); const c6 = ref()
const charts = []

const palette = ['#1e63b8','#0fb8a3','#14a866','#d99a23','#d44545','#5d6cba','#3b8fd0','#42c2a8']

function init() {
  // 1 部位TOP10
  const ch1 = echarts.init(c1.value); charts.push(ch1)
  ch1.setOption({
    color: palette,
    tooltip:{trigger:'axis'},
    grid:{left:50,right:20,top:20,bottom:60,containLabel:true},
    xAxis:{type:'category',data:data.sites.map(s=>s.name.replace(/^.{0,4}-/,'').slice(0,10)),
           axisLabel:{rotate:30,fontSize:10}},
    yAxis:{type:'value'},
    series:[{type:'bar',data:data.sites.map(s=>s.value),itemStyle:{color:'#1e63b8',borderRadius:[4,4,0,0]},barWidth:'60%'}]
  })
  // 2 年度趋势
  const ch2 = echarts.init(c2.value); charts.push(ch2)
  ch2.setOption({
    color: palette,
    tooltip:{trigger:'axis'},
    grid:{left:50,right:20,top:20,bottom:30,containLabel:true},
    xAxis:{type:'category',data:data.years.map(y=>y.year)},
    yAxis:{type:'value'},
    series:[{type:'line',smooth:true,data:data.years.map(y=>y.count),
             areaStyle:{color:new echarts.graphic.LinearGradient(0,0,0,1,[
               {offset:0,color:'#1e63b8'},{offset:1,color:'rgba(30,99,184,0.05)'}])},
             lineStyle:{color:'#1e63b8',width:2.5},itemStyle:{color:'#1e63b8'}}]
  })
  // 3 性别
  const ch3 = echarts.init(c3.value); charts.push(ch3)
  ch3.setOption({
    color: palette, tooltip:{trigger:'item'},
    legend:{bottom:0,textStyle:{fontSize:11}},
    series:[{type:'pie',radius:['40%','65%'],center:['50%','45%'],
             data:data.sexes,label:{fontSize:11}}]
  })
  // 4 年龄
  const ch4 = echarts.init(c4.value); charts.push(ch4)
  ch4.setOption({
    color: palette, tooltip:{trigger:'axis'},
    grid:{left:50,right:20,top:20,bottom:60,containLabel:true},
    xAxis:{type:'category',data:data.ages.map(a=>a.name.replace(' years','')),axisLabel:{rotate:30,fontSize:10}},
    yAxis:{type:'value'},
    series:[{type:'bar',data:data.ages.map(a=>a.value),itemStyle:{color:'#0fb8a3',borderRadius:[4,4,0,0]},barWidth:'60%'}]
  })
  // 5 生存
  const ch5 = echarts.init(c5.value); charts.push(ch5)
  ch5.setOption({
    color: palette, tooltip:{trigger:'item'},
    legend:{bottom:0,textStyle:{fontSize:11}},
    series:[{type:'pie',radius:'65%',center:['50%','45%'],data:data.vitals,label:{fontSize:11}}]
  })
  // 6 种族
  const ch6 = echarts.init(c6.value); charts.push(ch6)
  ch6.setOption({
    color: palette, tooltip:{trigger:'item'},
    legend:{bottom:0,type:'scroll',textStyle:{fontSize:10}},
    series:[{type:'pie',radius:['35%','60%'],center:['50%','45%'],data:data.races,label:{fontSize:11}}]
  })
}

onMounted(async () => {
  const res = await apiDashboard()
  Object.assign(data, res.data)
  await nextTick()
  init()
  window.addEventListener('resize', resize)
})
function resize() { charts.forEach(c=>c.resize()) }
</script>

<style scoped>
.dashboard {
  height: calc(100vh - 60px);
  display: flex; flex-direction: column;
  padding: 14px; gap: 12px; overflow: hidden;
}
.stat-row {
  display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px;
}
.stat-card {
  background:#fff; border-radius:8px; padding:14px 18px;
  display:flex; align-items:center; gap:14px;
  box-shadow:0 2px 8px rgba(31,45,61,0.05);
}
.stat-icon { width:48px; height:48px; border-radius:10px; display:flex; align-items:center; justify-content:center; font-size:24px;}
.stat-info { flex:1;}
.stat-num { font-size:22px; font-weight:700; color:#1f2d3d;}
.stat-label { font-size:12px; color:#8492a6; margin-top:2px;}

.chart-grid {
  flex:1; display: grid; grid-template-columns: repeat(3, 1fr); grid-template-rows: 1fr 1fr;
  gap: 12px; overflow: hidden;
}
.chart-card {
  background:#fff; border-radius:8px; padding:12px;
  display:flex; flex-direction:column;
  box-shadow:0 2px 8px rgba(31,45,61,0.05);
  min-height: 0; min-width: 0;
}
.chart { flex:1; min-height: 0; }
.card-title { font-size:14px; font-weight:600; color:#1f2d3d; margin-bottom:6px;
  display:flex; align-items:center; }
.card-title::before {
  content:''; width:3px; height:13px; background:#1e63b8; margin-right:8px; border-radius:2px;
}
</style>
