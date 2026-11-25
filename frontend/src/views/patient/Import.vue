<template>
  <div class="page-container">
    <el-card>
      <div class="card-title">数据导入说明</div>
      <p style="color:#4a5568;line-height:1.8;">
        本系统已通过后端 <code>backend/import_data.py</code> 脚本将
        <code>data/cancerdata.csv</code> （SEER 公开癌症数据集）导入数据库。<br/>
        目前已加载 <strong>5000</strong> 条数据用于演示，如需导入全量 22 万+ 数据，
        请修改 <code>import_data.py</code> 中的 <code>LIMIT</code> 参数后重新执行。
      </p>
      <el-divider />
      <div class="card-title">单条录入</div>
      <p style="color:#8492a6;">前往 <router-link to="/patient/list" style="color:#1e63b8;">患者列表</router-link>，点击右上角"新增"按钮录入数据。</p>
    </el-card>
  </div>
</template>
