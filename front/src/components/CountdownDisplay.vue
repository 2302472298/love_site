<script setup lang="ts">
import { ref, onMounted } from 'vue'
import CountdownTimer from './CountdownTimer.vue'
import { countdownApi } from '../services/api'

// 定义倒计时数据接口
interface Countdown {
  id: number
  targetDate: string
  title: string
  description: string
}

// 响应式数据
const countdowns = ref<Countdown[]>([])
const loading = ref(true)
const error = ref<string | null>(null)

// 从API获取倒计时数据
const fetchCountdowns = async () => {
  try {
    loading.value = true
    error.value = null
    
    const response = await countdownApi.getAll()
    
    // 定义后端返回的数据类型
    interface BackendCountdown {
      id: number
      target_date: string
      title: string
      description?: string
    }
    
    // 添加调试日志，查看原始响应数据
    console.log('Countdown API Response:', response);
    
    // 转换后端数据格式（下划线转驼峰）并标准化日期格式
    countdowns.value = response.map((item: BackendCountdown) => {
      console.log('Raw countdown item:', item);
      // 标准化日期格式，确保是有效的ISO字符串
      let formattedDate = item.target_date;
      try {
        // 尝试解析日期并转换为ISO格式
        const dateObj = new Date(item.target_date);
        console.log('Date parsing attempt:', item.target_date, dateObj, isNaN(dateObj.getTime()));
        if (!isNaN(dateObj.getTime())) {
          formattedDate = dateObj.toISOString();
        } else {
          // 如果日期无效，设置一个默认的未来日期
          console.log('Invalid date, using default future date');
          formattedDate = new Date(new Date().setDate(new Date().getDate() + 30)).toISOString();
        }
      } catch (e) {
        console.error('Failed to parse date:', item.target_date, e);
        // 如果日期无效，设置一个默认的未来日期
        formattedDate = new Date(new Date().setDate(new Date().getDate() + 30)).toISOString();
      }
      
      return {
        id: item.id,
        targetDate: formattedDate,
        title: item.title,
        description: item.description || ''
      };
    })
    
  } catch (err) {
    console.error('Failed to fetch countdown data:', err)
    error.value = '获取倒计时数据失败，请稍后重试'
    
    // 提供默认数据作为后备
    countdowns.value = [
      {
        id: 1,
        targetDate: new Date(new Date().setDate(new Date().getDate() + 30)).toISOString(),
        title: '我们的周年纪念',
        description: '期待与你一起庆祝这个特别的日子'
      }
    ]
  } finally {
    loading.value = false
  }
}

// 组件挂载时获取数据
onMounted(() => {
  fetchCountdowns()
})
</script>

<template>
  <div class="countdown-display-container">
    <!-- 加载状态 -->
    <div v-if="loading" class="text-center py-16">
      <div class="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-primary mx-auto mb-4"></div>
      <p class="text-primary font-orbitron">加载中...</p>
    </div>
    
    <!-- 错误状态 -->
    <div v-else-if="error" class="text-center py-16">
      <div class="text-red-500 mb-4">
        <i class="fas fa-exclamation-triangle text-4xl"></i>
      </div>
      <p class="text-white mb-4">{{ error }}</p>
      <button 
        @click="fetchCountdowns"
        class="px-6 py-2 bg-primary hover:bg-primary/80 text-white rounded-md transition-colors"
      >
        重试
      </button>
    </div>
    
    <!-- 无倒计时数据 -->
    <div v-else-if="countdowns.length === 0" class="text-center py-16">
      <p class="text-white/70">暂无倒计时数据</p>
    </div>
    
    <!-- 倒计时显示 -->
    <div class="grid grid-cols-1 sm:grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
      <CountdownTimer
        v-for="countdown in countdowns"
        :key="countdown.id"
        :target-date="countdown.targetDate"
        :title="countdown.title"
        :description="countdown.description"
      />
    </div>
  </div>
</template>

<style scoped>
/* 加载动画样式 */
.animate-spin {
  animation: spin 1s linear infinite;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

/* 响应式调整 */
@media (max-width: 768px) {
  .grid {
    grid-template-columns: 1fr;
    gap: 4;
  }
}
</style>
