<template>
  <component :is="HomeComp" />
</template>

<script setup>
import { computed, defineAsyncComponent } from 'vue'
import { useUserStore } from '@/store/user'

const us = useUserStore()
const AdminHome = defineAsyncComponent(() => import('@/views/home/AdminHome.vue'))
const ResearcherHome = defineAsyncComponent(() => import('@/views/home/ResearcherHome.vue'))
const UserHome = defineAsyncComponent(() => import('@/views/home/UserHome.vue'))

const HomeComp = computed(() => {
  const r = us.userInfo?.roleId
  if (r === 1) return AdminHome
  if (r === 2) return ResearcherHome
  return UserHome
})
</script>
