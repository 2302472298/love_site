<script setup lang="ts">
import { onMounted, onUnmounted, ref } from 'vue'



const canvasRef = ref<HTMLCanvasElement | null>(null)
let animationFrameId: number

// 创建星空背景
const createStars = () => {
  if (!canvasRef.value) return
  
  const canvas = canvasRef.value
  const ctx = canvas.getContext('2d')
  if (!ctx) return
  
  // 设置画布大小
  const resizeCanvas = () => {
    canvas.width = window.innerWidth
    canvas.height = window.innerHeight
  }
  
  resizeCanvas()
  
  // 生成星星数据
  interface Star {
    x: number
    y: number
    radius: number
    color: string
    speed: number
    opacity: number
  }
  
  // 检查是否是移动设备
  const isMobile = window.innerWidth < 768 || navigator.userAgent.match(/Mobile|iP(hone|od)|Android|BlackBerry|IEMobile|Kindle|Silk-Accelerated|(hpw|web)OS|Opera M(obi|ini)/)
  
  // 检查设备性能
  const connection = (navigator as any).connection
  const shouldReduceEffects = isMobile || 
    (connection && (connection.effectiveType === '2g' || connection.saveData)) ||
    (navigator as any).deviceMemory < 2 ||
    navigator.hardwareConcurrency < 2
  
  const densityFactor = shouldReduceEffects ? 3000 : isMobile ? 2000 : 1000
  const starCount = Math.floor(Math.min(canvas.width * canvas.height / densityFactor, shouldReduceEffects ? 100 : isMobile ? 200 : 500))
  
  const stars: Star[] = []
  
  for (let i = 0; i < starCount; i++) {
    stars.push({
      x: Math.random() * canvas.width,
      y: Math.random() * canvas.height,
      radius: isMobile ? Math.random() * 1 + 0.5 : Math.random() * 1.5,
      opacity: Math.random() * 0.8 + 0.2,
      color: 'rgba(255, 255, 255, 0.8)',
      speed: isMobile ? Math.random() * 0.3 + 0.1 : Math.random() * 0.5 + 0.1
    })
  }
  
  // 动画函数
  const animate = () => {
    ctx.clearRect(0, 0, canvas.width, canvas.height)
    
    // 检查是否需要减少效果
    const shouldReduceEffects = isMobile || (navigator as any).connection?.effectiveType === '2g'
    
    stars.forEach((star) => {
      // 绘制星星
      ctx.beginPath()
      ctx.arc(star.x, star.y, star.radius, 0, Math.PI * 2)
      
      // 闪烁效果 - 低性能设备降低频率
      if (Math.random() > (shouldReduceEffects ? 0.999 : 0.98)) {
        star.opacity = Math.random() * 0.8 + 0.2
      }
      
      ctx.fillStyle = `rgba(255, 255, 255, ${star.opacity})`
      ctx.fill()
      
      // 非低性能设备添加光晕效果
      if (!shouldReduceEffects) {
        ctx.beginPath()
        ctx.arc(star.x, star.y, star.radius * 2, 0, Math.PI * 2)
        ctx.fillStyle = `rgba(255, 255, 255, ${star.opacity * 0.2})`
        ctx.fill()
      }
      
      // 星星移动（视差效果）- 低性能设备降低速度
      const speedMultiplier = shouldReduceEffects ? 0.5 : 1
      star.y -= star.speed * speedMultiplier
      if (star.y < -star.radius) {
        star.y = canvas.height + star.radius
      }
    })
    
    animationFrameId = requestAnimationFrame(animate)
  }
  
  animate()
}

// 防抖函数
const debounce = <T extends (...args: any[]) => any>(func: T, wait: number) => {
  let timeout: ReturnType<typeof setTimeout> | null = null
  return (...args: Parameters<T>) => {
    if (timeout) clearTimeout(timeout)
    timeout = setTimeout(() => func(...args), wait)
  }
}

// 处理窗口大小变化
const handleResize = () => {
  if (!canvasRef.value) return
  canvasRef.value.width = window.innerWidth
  canvasRef.value.height = window.innerHeight
  // 重新创建星星以适应新尺寸
  createStars()
}

// 防抖处理resize事件
const debouncedResize = debounce(handleResize, 300)

// 处理滚动事件调整星星速度
const handleScroll = () => {
  // 这里可以根据滚动位置调整星星速度
}

onMounted(() => {
  // 使用requestAnimationFrame确保在DOM完全加载后初始化
  requestAnimationFrame(() => {
    createStars()
  })
  
  // 添加滚动监听器
  window.addEventListener('scroll', handleScroll)
  
  // 监听电池状态和网络状态，用于性能优化
  if ((navigator as any).battery) {
    (navigator as any).battery.addEventListener('levelchange', handleResize)
    (navigator as any).battery.addEventListener('chargingchange', handleResize)
  }
})

onUnmounted(() => {
  cancelAnimationFrame(animationFrameId)
  window.removeEventListener('resize', debouncedResize)
  window.removeEventListener('scroll', handleScroll)
  
  // 清理电池状态监听器
  if ((navigator as any).battery) {
    (navigator as any).battery.removeEventListener('levelchange', handleResize)
    (navigator as any).battery.removeEventListener('chargingchange', handleResize)
  }
})
</script>

<template>
  <canvas 
    ref="canvasRef" 
    class="fixed inset-0 w-full h-full pointer-events-none z-0"
  ></canvas>
</template>

<style scoped>
canvas {
  background: transparent;
}
</style>