<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'

// 组件属性
interface Props {
  targetDate: string
  title: string
  description?: string
}

const props = withDefaults(defineProps<Props>(), {
  targetDate: '',
  description: ''
})

// 倒计时状态
const timeLeft = ref({
  days: 0,
  hours: 0,
  minutes: 0,
  seconds: 0
})

const isExpired = ref(false)
let timerId: number

// 计算剩余时间
const calculateTimeLeft = () => {
  try {
    const targetDate = new Date(props.targetDate)
    
    // 验证目标日期是否有效
    if (isNaN(targetDate.getTime())) {
      console.error('Invalid target date:', props.targetDate)
      isExpired.value = true
      return
    }
    
    const difference = targetDate.getTime() - new Date().getTime()
    
    if (difference > 0) {
      isExpired.value = false
      timeLeft.value = {
        days: Math.floor(difference / (1000 * 60 * 60 * 24)),
        hours: Math.floor((difference % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60)),
        minutes: Math.floor((difference % (1000 * 60 * 60)) / (1000 * 60)),
        seconds: Math.floor((difference % (1000 * 60)) / 1000)
      }
    } else {
      isExpired.value = true
    }
  } catch (error) {
    console.error('Error calculating time left:', error)
    isExpired.value = true
  }
}

// 格式化数字，确保两位数显示
const formatNumber = (num: number) => {
  return num.toString().padStart(2, '0')
}

// 启动倒计时
onMounted(() => {
  calculateTimeLeft()
  timerId = window.setInterval(calculateTimeLeft, 1000)
})

// 清理定时器
onUnmounted(() => {
  clearInterval(timerId)
})
</script>

<template>
  <div class="countdown-card relative overflow-hidden rounded-2xl border border-primary/30 bg-gradient-to-br from-dark/70 to-dark/90 backdrop-blur-md p-6 shadow-2xl transition-all duration-700 hover:shadow-primary/30 hover:-translate-y-1">
    <!-- 装饰元素 -->
    <div class="absolute top-0 right-0 w-40 h-40 bg-primary/5 rounded-full blur-3xl -mr-20 -mt-20"></div>
    <div class="absolute bottom-0 left-0 w-40 h-40 bg-pink-500/5 rounded-full blur-3xl -ml-20 -mb-20"></div>
    
    <!-- 标题区域 -->
    <div class="relative z-10 mb-6">
      <h3 class="font-orbitron font-bold text-2xl md:text-3xl text-white text-center bg-clip-text text-transparent bg-gradient-to-r from-primary to-pink-400 mb-2">{{ title }}</h3>
      <p v-if="description" class="text-white/70 text-center text-sm md:text-base line-clamp-2">
        {{ description }}
      </p>
    </div>
    
    <!-- 倒计时显示 -->
    <div v-if="!isExpired" class="relative z-10">
      <div class="grid grid-cols-4 gap-3 md:gap-5">
        <!-- 天 -->
        <div class="countdown-block flex flex-col items-center">
          <div class="time-value relative rounded-lg bg-gradient-to-br from-dark to-dark/80 p-4 border border-primary/20 w-full text-center overflow-hidden group shadow-lg">
            <!-- 背景光效 -->
            <div class="absolute top-0 left-0 w-full h-full bg-gradient-to-br from-primary/5 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
            <!-- 装饰边框 -->
            <div class="absolute inset-0 rounded-lg border border-transparent bg-gradient-to-r from-primary/50 to-pink-500/50 opacity-0 group-hover:opacity-100 transition-opacity duration-500 animate-border-pulse"></div>
            
            <!-- 数值 -->
            <span class="font-orbitron font-bold text-3xl md:text-4xl lg:text-5xl text-white block z-10 relative">
              {{ formatNumber(timeLeft.days) }}
              <span class="absolute -bottom-3 left-0 right-0 font-inter font-normal text-[10px] md:text-xs text-white/60">天</span>
            </span>
          </div>
        </div>
        
        <!-- 时 -->
        <div class="countdown-block flex flex-col items-center">
          <div class="time-value relative rounded-lg bg-gradient-to-br from-dark to-dark/80 p-4 border border-primary/20 w-full text-center overflow-hidden group shadow-lg">
            <div class="absolute top-0 left-0 w-full h-full bg-gradient-to-br from-primary/5 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
            <div class="absolute inset-0 rounded-lg border border-transparent bg-gradient-to-r from-primary/50 to-pink-500/50 opacity-0 group-hover:opacity-100 transition-opacity duration-500 animate-border-pulse"></div>
            
            <span class="font-orbitron font-bold text-3xl md:text-4xl lg:text-5xl text-white block z-10 relative">
              {{ formatNumber(timeLeft.hours) }}
              <span class="absolute -bottom-3 left-0 right-0 font-inter font-normal text-[10px] md:text-xs text-white/60">时</span>
            </span>
          </div>
        </div>
        
        <!-- 分 -->
        <div class="countdown-block flex flex-col items-center">
          <div class="time-value relative rounded-lg bg-gradient-to-br from-dark to-dark/80 p-4 border border-primary/20 w-full text-center overflow-hidden group shadow-lg">
            <div class="absolute top-0 left-0 w-full h-full bg-gradient-to-br from-primary/5 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
            <div class="absolute inset-0 rounded-lg border border-transparent bg-gradient-to-r from-primary/50 to-pink-500/50 opacity-0 group-hover:opacity-100 transition-opacity duration-500 animate-border-pulse"></div>
            
            <span class="font-orbitron font-bold text-3xl md:text-4xl lg:text-5xl text-white block z-10 relative">
              {{ formatNumber(timeLeft.minutes) }}
              <span class="absolute -bottom-3 left-0 right-0 font-inter font-normal text-[10px] md:text-xs text-white/60">分</span>
            </span>
          </div>
        </div>
        
        <!-- 秒 -->
        <div class="countdown-block flex flex-col items-center">
          <div class="time-value relative rounded-lg bg-gradient-to-br from-dark to-dark/80 p-4 border border-primary/20 w-full text-center overflow-hidden group shadow-lg">
            <div class="absolute top-0 left-0 w-full h-full bg-gradient-to-br from-primary/10 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
            <div class="absolute inset-0 rounded-lg border border-transparent bg-gradient-to-r from-primary/50 to-pink-500/50 opacity-50 animate-border-pulse"></div>
            
            <span class="font-orbitron font-bold text-3xl md:text-4xl lg:text-5xl text-white block z-10 relative animate-pulse-slow">
              {{ formatNumber(timeLeft.seconds) }}
              <span class="absolute -bottom-3 left-0 right-0 font-inter font-normal text-[10px] md:text-xs text-white/60">秒</span>
            </span>
          </div>
        </div>
      </div>
    </div>
    
    <!-- 已过期显示 -->
    <div v-else class="relative z-10 text-center py-6">
      <div class="inline-block p-3 rounded-full bg-green-500/20 mb-3">
        <i class="fas fa-calendar-check text-green-400 text-2xl"></i>
      </div>
      <p class="text-white/90 text-lg md:text-xl font-medium mb-1">这个特殊的日子已经到来！</p>
      <p class="text-white/70 font-orbitron text-sm md:text-base">让我们一起庆祝这美好的时刻 💖</p>
    </div>
    
    <!-- 底部装饰条 -->
    <div class="absolute bottom-0 left-0 right-0 h-1 bg-gradient-to-r from-primary to-pink-500"></div>
  </div>
</template>

<style scoped>
/* 主要动画效果 */
@keyframes border-pulse {
  0%, 100% {
    opacity: 0.3;
    box-shadow: 0 0 5px rgba(124, 58, 237, 0.3);
  }
  50% {
    opacity: 0.8;
    box-shadow: 0 0 15px rgba(124, 58, 237, 0.5);
  }
}

@keyframes pulse-slow {
  0%, 100% {
    opacity: 1;
  }
  50% {
    opacity: 0.8;
  }
}

/* 卡片样式 */
.countdown-card {
  min-height: 320px;
  display: flex;
  flex-direction: column;
}

/* 数字块样式 */
.time-value {
  min-height: 120px;
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
}

.time-value::before {
  content: '';
  position: absolute;
  top: 1px;
  left: 1px;
  right: 1px;
  bottom: 1px;
  background: linear-gradient(45deg, rgba(124, 58, 237, 0.1), transparent);
  border-radius: calc(var(--rounded-lg, 0.5rem) - 1px);
  pointer-events: none;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .countdown-card {
    min-height: 280px;
    padding: 5px;
  }
  
  .time-value {
    min-height: 100px;
    padding: 3px;
  }
  
  .countdown-block .time-value span {
    font-size: 2.5rem !important;
  }
}

@media (max-width: 640px) {
  .grid {
    grid-template-columns: 2fr 2fr;
    gap: 4;
  }
  
  .countdown-card {
    min-height: 250px;
  }
  
  .time-value {
    min-height: 90px;
  }
  
  .countdown-block .time-value span {
    font-size: 2rem !important;
  }
  
  h3 {
    font-size: 1.5rem !important;
  }
}

@media (max-width: 480px) {
  .countdown-card {
    min-height: 220px;
    padding: 4px;
  }
  
  .time-value {
    min-height: 80px;
  }
  
  .countdown-block .time-value span {
    font-size: 1.5rem !important;
  }
  
  .countdown-block .time-value span span {
    font-size: 0.7rem !important;
  }
}

/* 交互效果 */
.countdown-card:hover .time-value {
  transform: scale(1.02);
  transition: transform 0.3s ease;
}

/* 深度和阴影效果 */
.countdown-card {
  box-shadow: 
    0 10px 15px -3px rgba(0, 0, 0, 0.3),
    0 4px 6px -4px rgba(0, 0, 0, 0.2),
    inset 0 -1px 0 0 rgba(255, 255, 255, 0.1);
}

/* 确保动画正常工作 */
.animate-border-pulse {
  animation: border-pulse 3s infinite;
}

.animate-pulse-slow {
  animation: pulse-slow 1s infinite;
}
</style>