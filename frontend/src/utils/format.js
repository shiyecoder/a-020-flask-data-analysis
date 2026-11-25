// 全局时间格式化函数
import dayjs from 'dayjs'

/**
 * 格式化时间，全局统一处理
 * @param {string|Date|number} val
 * @param {string} fmt 默认 YYYY-MM-DD HH:mm:ss
 */
export function formatTime(val, fmt = 'YYYY-MM-DD HH:mm:ss') {
  if (!val) return '-'
  const d = dayjs(val)
  if (!d.isValid()) return val
  return d.format(fmt)
}

export function formatDate(val) {
  return formatTime(val, 'YYYY-MM-DD')
}

/** 拼接完整图片URL */
export function fullImageUrl(url) {
  if (!url) return ''
  if (url.startsWith('http')) return url
  return url
}
