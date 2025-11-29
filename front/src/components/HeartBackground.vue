<script setup lang="ts">
import { ref, onMounted, onBeforeUnmount } from 'vue'

const hearts = ref<HTMLElement[]>([])
const container = ref<HTMLElement | null>(null)
const animationFrameId = ref<number | null>(null)

// 爱心的配置参数
interface HeartConfig {
  x: number
  y: number
  size: number
  speedX: number
  speedY: number
  rotation: number
  rotationSpeed: number
  color: string
  opacity: number
  htmlElement: HTMLElement
}

const heartConfigs = ref<HeartConfig[]>([])

// 创建爱心元素
const createHeart = () => {
  if (!container.value) return
  
  const heart = document.createElement('div')
  heart.className = 'absolute'
  heart.innerHTML = '❤️' // 使用爱心emoji
  heart.style.pointerEvents = 'none'
  heart.style.zIndex = '0'
  
  // 随机配置
  const size = Math.random() * 12 + 8 // 8-20px
  const startX = Math.random() * container.value.clientWidth
  const startY = -size
  const speedX = (Math.random() - 0.5) * 0.5 // -0.25到0.25px/frame
  const speedY = Math.random() * 1 + 0.5 // 0.5-1.5px/frame
  const rotation = Math.random() * 360
  const rotationSpeed = (Math.random() - 0.5) * 2 // -1到1度/frame
  
  // 随机颜色变化
  const colors = ['rgba(255, 0, 85, 0.8)', 'rgba(255, 105, 180, 0.8)', 'rgba(255, 20, 147, 0.8)', 'rgba(255, 0, 128, 0.8)']
  const color = colors[Math.floor(Math.random() * colors.length)]
  
  // 设置样式
  heart.style.fontSize = `${size}px`
  heart.style.left = `${startX}px`
  heart.style.top = `${startY}px`
  heart.style.opacity = '0'
  heart.style.transform = `rotate(${rotation}deg)`
  heart.style.transition = 'opacity 0.5s ease'
  
  // 添加到容器
  container.value.appendChild(heart)
  
  // 淡入效果
  setTimeout(() => {
    if (heart) heart.style.opacity = '0.7'
  }, 50)
  
  // 添加到状态管理
  hearts.value.push(heart)
  heartConfigs.value.push({
      x: startX,
      y: startY,
      size,
      speedX,
      speedY,
      rotation,
      rotationSpeed,
      color: color || 'rgba(255, 0, 85, 0.8)',
      opacity: 0.7,
      htmlElement: heart as HTMLElement
    })
  
  // 限制最大数量
  if (hearts.value.length > 20) { // 减少最大数量以提高性能
    removeHeart(0)
  }
}

// 移除爱心元素
const removeHeart = (index: number) => {
  if (hearts.value[index] && container.value) {
    // 淡出效果
    hearts.value[index].style.opacity = '0'
    setTimeout(() => {
      if (hearts.value[index] && container.value) {
        container.value.removeChild(hearts.value[index])
        hearts.value.splice(index, 1)
        heartConfigs.value.splice(index, 1)
      }
    }, 500)
  }
}

// 动画循环
const animate = () => {
  if (!container.value) return
  
  const containerHeight = container.value.clientHeight
  const containerWidth = container.value.clientWidth
  
  // 更新每个爱心的位置和旋转
  heartConfigs.value.forEach((config, index) => {
    // 更新位置
    config.x += config.speedX
    config.y += config.speedY
    config.rotation += config.rotationSpeed
    
    // 应用更新
    const heart = config.htmlElement
    if (heart) {
      heart.style.left = `${config.x}px`
      heart.style.top = `${config.y}px`
      heart.style.transform = `rotate(${config.rotation}deg)`
    }
    
    // 检查是否需要移除
    if (config.y > containerHeight + config.size || config.x < -config.size || config.x > containerWidth + config.size) {
      removeHeart(index)
    }
  })
  
  animationFrameId.value = requestAnimationFrame(animate)
}

// 创建爱心定时器
let createHeartTimer: number | null = null

onMounted(() => {
  // 开始创建爱心
  createHeartTimer = window.setInterval(() => {
    createHeart()
  }, 500) as unknown as number // 增加间隔以减少性能消耗
  
  // 开始动画循环
  animate()
})

onBeforeUnmount(() => {
  // 清理定时器和动画
  if (createHeartTimer !== null) {
    clearInterval(createHeartTimer)
  }
  
  if (animationFrameId.value !== null) {
    cancelAnimationFrame(animationFrameId.value)
  }
  
  // 清理所有爱心元素
  if (container.value) {
    hearts.value.forEach(heart => {
      if (container.value?.contains(heart)) {
        container.value.removeChild(heart)
      }
    })
    hearts.value = []
    heartConfigs.value = []
  }
})
</script>

<template>
  <div ref="container" class="absolute inset-0 overflow-hidden pointer-events-none -z-10"></div>
</template>

<style scoped>
/* 确保容器正确定位 */
/* 组件样式已通过Tailwind类名实现 */
</style>