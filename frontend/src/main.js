// 应用入口
import { createApp } from 'vue'
import { createPinia } from 'pinia'
import ElementPlus from 'element-plus'
import * as ElementPlusIconsVue from '@element-plus/icons-vue'
import zhCn from 'element-plus/dist/locale/zh-cn.mjs'
import 'element-plus/dist/index.css'

import App from './App.vue'
import router from './router'
import { formatTime, formatDate, fullImageUrl } from './utils/format'
import './styles/global.css'

const app = createApp(App)

// 注册所有图标
for (const [key, comp] of Object.entries(ElementPlusIconsVue)) {
  app.component(key, comp)
}

// 全局工具函数
app.config.globalProperties.$formatTime = formatTime
app.config.globalProperties.$formatDate = formatDate
app.config.globalProperties.$img = fullImageUrl

app.use(createPinia())
app.use(router)
app.use(ElementPlus, { locale: zhCn })
app.mount('#app')
