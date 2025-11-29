<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'

// 设置起始日期
const startDate = new Date('2025-07-24')
const days = ref(0)
const hours = ref(0)
const minutes = ref(0)
const seconds = ref(0)
let timer: number | null = null

// 计算从起始日期到现在的时间差
const calculateTimeDifference = () => {
  const now = new Date()
  const difference = now.getTime() - startDate.getTime()
  
  // 计算天、时、分、秒
  days.value = Math.floor(difference / (1000 * 60 * 60 * 24))
  const remainingHours = Math.floor((difference % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60))
  hours.value = remainingHours < 10 ? 0 : Math.floor(remainingHours / 10) * 10
  minutes.value = Math.floor((difference % (1000 * 60 * 60)) / (1000 * 60))
  seconds.value = Math.floor((difference % (1000 * 60)) / 1000)
}

// 格式化数字，确保两位数显示
const formatNumber = (num: number): string => {
  return num.toString().padStart(2, '0')
}

// 组件挂载时启动计时器
onMounted(() => {
  calculateTimeDifference() // 立即计算一次
  timer = window.setInterval(calculateTimeDifference, 1000)
})

// 组件卸载时清除计时器
onUnmounted(() => {
  if (timer) {
    clearInterval(timer)
  }
})
</script>

<template>
  <div class="love-counter relative z-10">
    <div class="py-6 md:py-8">
      <!-- 动态颜色标题 -->
      <p class="font-orbitron mb-4 text-center text-lg md:text-xl bg-clip-text text-transparent bg-gradient-to-r from-pink-400 via-purple-500 to-blue-500 animate-gradient-x">我们在一起的时光</p>
      
      <div class="flex flex-col md:flex-row gap-4 items-center justify-center">
        <!-- 天数 -->
        <div class="text-center relative group">
          <div class="absolute inset-0 bg-primary/10 rounded-full blur-xl opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
          <div class="text-4xl md:text-6xl font-bold text-primary font-orbitron text-shadow-lg relative z-10">
            {{ days }}
          </div>
          <div class="text-white/60 text-xs md:text-sm mt-1">天</div>
        </div>
        
        <!-- 分隔符 -->
        <div class="text-white/40 text-4xl md:text-6xl font-bold animate-pulse">:</div>
        
        <!-- 小时 -->
        <div class="text-center relative group">
          <div class="absolute inset-0 bg-white/5 rounded-full blur-lg opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
          <div class="text-4xl md:text-6xl font-bold text-white font-orbitron text-shadow relative z-10">
            {{ formatNumber(hours) }}
          </div>
          <div class="text-white/60 text-xs md:text-sm mt-1">小时</div>
        </div>
        
        <!-- 分隔符 -->
        <div class="text-white/40 text-4xl md:text-6xl font-bold animate-pulse">:</div>
        
        <!-- 分钟 -->
        <div class="text-center relative group">
          <div class="absolute inset-0 bg-white/5 rounded-full blur-lg opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
          <div class="text-4xl md:text-6xl font-bold text-white font-orbitron text-shadow relative z-10">
            {{ formatNumber(minutes) }}
          </div>
          <div class="text-white/60 text-xs md:text-sm mt-1">分钟</div>
        </div>
        
        <!-- 分隔符 -->
        <div class="text-white/40 text-4xl md:text-6xl font-bold animate-pulse">:</div>
        
        <!-- 秒钟 -->
        <div class="text-center relative group">
          <div class="absolute inset-0 bg-white/5 rounded-full blur-lg opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
          <div class="text-4xl md:text-6xl font-bold text-white font-orbitron text-shadow relative z-10">
            {{ formatNumber(seconds) }}
          </div>
          <div class="text-white/60 text-xs md:text-sm mt-1">秒钟</div>
        </div>
      </div>
    </div>
    
    <!-- 背景装饰效果 -->
    <div class="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 w-full max-w-2xl h-32 bg-primary/20 rounded-full blur-3xl opacity-20 animate-pulse-slow"></div>
  </div>
</template>

<style scoped>
.love-counter {
  display: flex;
  justify-content: center;
  margin: 2rem 0;
  position: relative;
  overflow: visible;
}

/* 响应式调整 */
@media (max-width: 640px) {
  .love-counter {
    margin: 1.5rem 0;
  }
  
  .text-4xl {
    font-size: 1.5rem;
  }
  
  .text-6xl {
    font-size: 2rem;
  }
  
  /* 在移动端减小间距 */
  .gap-4 {
    gap: 1rem;
  }
}

/* 脉冲动画效果 */
.animate-pulse {
  animation: pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
}

@keyframes pulse {
  0%, 100% {
    opacity: 0.6;
  }
  50% {
    opacity: 1;
  }
}

/* 缓慢脉冲动画 */
.animate-pulse-slow {
  animation: pulseSlow 4s cubic-bezier(0.4, 0, 0.6, 1) infinite;
}

@keyframes pulseSlow {
  0%, 100% {
    opacity: 0.2;
    transform: translate(-50%, -50%) scale(1);
  }
  50% {
    opacity: 0.3;
    transform: translate(-50%, -50%) scale(1.05);
  }
}

/* 文字阴影增强 */
.text-shadow-lg {
  text-shadow: 0 0 10px rgba(255, 0, 127, 0.6), 0 0 20px rgba(255, 0, 127, 0.4), 0 0 30px rgba(255, 0, 127, 0.2);
}

.text-shadow {
  text-shadow: 0 0 5px rgba(255, 255, 255, 0.5), 0 0 10px rgba(255, 255, 255, 0.3);
}

/* 渐变文本动画 */
.animate-gradient-x {
  background-size: 200% auto;
  animation: gradientMove 8s ease infinite;
}

@keyframes gradientMove {
  0% {
    background-position: 0% 50%;
  }
  50% {
    background-position: 100% 50%;
  }
  100% {
    background-position: 0% 50%;
  }
}
</style>