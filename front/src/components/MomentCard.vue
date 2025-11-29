<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'

// 组件属性
interface Props {
  imageUrl: string
  title: string
  description: string
  date: string
  aspectRatio?: number
  isMobile?: boolean
  animationDelay?: number
}

const props = withDefaults(defineProps<Props>(), {
  imageUrl: '',
  title: '',
  description: '',
  date: '',
  aspectRatio: 0.75, // 默认4:3比例
  isMobile: false,
  animationDelay: 0
})

// 状态
const isHovered = ref(false)
const isLoaded = ref(false)
const hasError = ref(false)

// 计算图片尺寸
const imageDimensions = computed(() => {
  if (props.isMobile) {
    return {
      width: 300,
      height: Math.round(300 / props.aspectRatio)
    }
  }
  return {
    width: 600,
    height: Math.round(600 / props.aspectRatio)
  }
})

// 计算优化后的图片URL
const optimizedImageUrl = computed(() => {
  const { width, height } = imageDimensions.value
  // 替换URL中的尺寸并添加质量参数
  return props.imageUrl
    .replace(/\/(\d+)\/(\d+)/, `/${width}/${height}`)
    .replace(/\.jpg$|\.png$|\.jpeg$/, '$&?auto=format&quality=85')
})

// 检查是否为低性能设备
const isLowPerformanceDevice = () => {
  const connection = (navigator as any).connection
  return (navigator as any).deviceMemory < 2 || 
         navigator.hardwareConcurrency < 2 ||
         (connection && (connection.effectiveType === '2g' || connection.saveData))
}

// 图片加载处理
const handleImageLoad = () => {
  // 在低性能设备上立即显示图片，不使用淡入动画
  if (isLowPerformanceDevice()) {
    isLoaded.value = true
  } else {
    // 添加淡入动画
    setTimeout(() => {
      isLoaded.value = true
    }, 50)
  }
}

// 图片错误处理
const handleImageError = () => {
  hasError.value = true
  // 可以在这里设置备用图片
}

// 触摸设备优化 - 使用轻触代替悬停
const handleTouchStart = () => {
  if (!props.isMobile) return
  isHovered.value = true
}

const handleTouchEnd = () => {
  if (!props.isMobile) return
  // 添加延迟以允许用户看到悬停效果
  setTimeout(() => {
    isHovered.value = false
  }, 300)
}

// 检测是否为触摸设备（已注释，因为当前未使用）
// const isTouchDevice = () => {
//   return 'ontouchstart' in window || navigator.maxTouchPoints > 0
// }

// 已移除未使用的鼠标事件处理函数，模板中使用了内联事件处理

// 组件挂载时的优化
onMounted(() => {
  // 确保在移动设备上禁用悬停效果
  if (props.isMobile) {
    isHovered.value = false
  }
})
</script>

<template>
  <div 
    class="relative group overflow-hidden rounded-xl shadow-lg transition-all duration-300"
    :style="{ animationDelay: `${animationDelay}s` }"
    :class="{
      'transform hover:-translate-y-2 hover:shadow-xl hover:shadow-primary/20': !isMobile && isHovered,
      'touch-active': isMobile && isHovered
    }"
    @mouseenter="!isMobile && (isHovered = true)"
    @mouseleave="!isMobile && (isHovered = false)"
    @touchstart="handleTouchStart"
    @touchend="handleTouchEnd"
    @touchcancel="isHovered = false"
    role="group"
    aria-roledescription="照片卡片"
  >
    <!-- 图片容器 -->
    <div 
      class="relative w-full overflow-hidden bg-gray-100"
      :style="{ paddingBottom: `${100 / aspectRatio}%` }"
    >
      <!-- 图片加载占位 -->
      <div 
        v-if="!isLoaded" 
        class="absolute inset-0 flex items-center justify-center bg-gray-200 animate-pulse"
      >
        <i class="fas fa-image text-gray-400 text-2xl"></i>
      </div>
      
      <!-- 错误状态 -->
      <div 
        v-else-if="hasError" 
        class="absolute inset-0 flex flex-col items-center justify-center bg-gray-200 p-4 text-center"
      >
        <i class="fas fa-exclamation-triangle text-red-400 text-3xl mb-2"></i>
        <p class="text-gray-600 text-sm">图片加载失败</p>
      </div>
      
      <!-- 图片 -->
      <img 
        v-else
        :src="optimizedImageUrl" 
        :alt="title"
        :width="imageDimensions.width"
        :height="imageDimensions.height"
        class="absolute inset-0 w-full h-full object-cover transition-transform duration-500 ease-out transform"
        :class="{ 
          'scale-110': isHovered,
          'opacity-0': !isLoaded,
          'opacity-100': isLoaded
        }"
        loading="lazy"
        @load="handleImageLoad"
        @error="handleImageError"
      />
      
      <!-- 渐变叠加层 - 优化为半透明，减少渲染压力 -->
      <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-black/30 to-transparent opacity-90"></div>
      
      <!-- 悬停时的发光效果 -->
      <div 
        v-if="!isMobile"
        class="absolute inset-0 bg-primary/30 opacity-0 transition-opacity duration-300"
        :class="{ 'opacity-100': isHovered }"
      ></div>
    </div>
    
    <!-- 卡片内容 -->
    <div class="absolute bottom-0 left-0 right-0 p-4 sm:p-6 transition-all duration-300">
      <!-- 日期标签 -->
      <div class="inline-block px-3 py-1 mb-3 bg-primary/20 rounded-full text-primary font-orbitron text-sm backdrop-blur-sm border border-primary/40">
        {{ date }}
      </div>
      
      <!-- 标题 -->
      <h3 class="font-orbitron font-bold text-lg sm:text-xl text-white mb-2 text-shadow">
        {{ title }}
      </h3>
      
      <!-- 描述 -->
      <p 
        class="text-white/70 font-inter text-sm line-clamp-2 transition-all duration-300"
        :class="{ 'line-clamp-none': isHovered && !isMobile, 'max-h-[4.5rem] overflow-y-auto': isHovered && !isMobile }"
      >
        {{ description }}
      </p>
      
      <!-- 查看按钮 - 在移动设备上简化效果 -->
      <button 
        class="mt-4 px-4 py-2 bg-primary/20 hover:bg-primary/30 border border-primary/40 rounded-full text-white text-sm transition-all duration-300"
        :class="{
          'opacity-0 transform translate-y-2': !isHovered || isMobile,
          'opacity-100 translate-y-0': isHovered && !isMobile,
          'opacity-80': isMobile
        }"
        aria-label="查看详情: {{ title }}"
        @click.stop
      >
        查看详情 <i class="fas fa-arrow-right ml-1"></i>
      </button>
    </div>
  </div>
</template>

<style scoped>
/* 卡片基础样式 */
.group {
  animation: fadeInUp 0.6s ease-out both;
  /* 性能优化 */
  will-change: transform, box-shadow;
  transform: translateZ(0);
  backface-visibility: hidden;
}

/* 动画定义 */
@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* 文本阴影增强可读性 */
.text-shadow {
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.5);
}

/* 移动设备触摸状态 */
.touch-active {
  transform: scale(0.98);
  box-shadow: 0 8px 16px rgba(255, 105, 180, 0.2);
}

/* 滚动条样式优化（用于展开的描述） */
.max-h-\[4\.5rem\]::-webkit-scrollbar {
  width: 4px;
}

.max-h-\[4\.5rem\]::-webkit-scrollbar-track {
  background: transparent;
}

.max-h-\[4\.5rem\]::-webkit-scrollbar-thumb {
  background: rgba(255, 255, 255, 0.3);
  border-radius: 2px;
}

.max-h-\[4\.5rem\]::-webkit-scrollbar-thumb:hover {
  background: rgba(255, 255, 255, 0.5);
}

/* 响应式优化 */
@media (max-width: 768px) {
  .group {
    animation-duration: 0.4s; /* 移动端更快的动画 */
  }
  
  /* 减少移动设备上的过渡效果以提升性能 */
  .group {
    transition: transform 0.15s ease, box-shadow 0.15s ease;
  }
  
  .absolute.inset-0.bg-primary\/30 {
    display: none; /* 移动设备上禁用发光效果，减少渲染压力 */
  }
  
  /* 简化移动设备上的内容布局 */
  .absolute.bottom-0 {
    padding: 0.75rem;
  }
  
  .inline-block.px-3 {
    padding: 0.25rem 0.75rem;
    font-size: 0.75rem;
  }
  
  h3 {
    font-size: 1rem !important;
    margin-bottom: 0.25rem !important;
  }
  
  p {
    font-size: 0.875rem;
    line-height: 1.4;
  }
}

/* 触摸设备优化 */
@media (hover: none) and (pointer: coarse) {
  /* 移除触摸设备上不必要的悬停效果 */
  .group:hover {
    transform: none !important;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1) !important;
  }
  
  .absolute.inset-0.bg-gradient-to-t {
    background: linear-gradient(to top, rgba(0, 0, 0, 0.7), rgba(0, 0, 0, 0.2), transparent);
  }
}

/* 减少动画偏好设置 */
@media (prefers-reduced-motion: reduce) {
  .group {
    animation: none;
    transition: none !important;
    will-change: auto;
  }
  
  img {
    transition: none !important;
  }
  
  .touch-active {
    transform: none;
  }
}

/* 高对比度模式支持 */
@media (prefers-contrast: high) {
  .inline-block.px-3 {
    background-color: var(--primary-color, #ff69b4) !important;
    color: white !important;
    border: none;
  }
  
  button {
    background-color: var(--primary-color, #ff69b4) !important;
    color: white !important;
    border: 2px solid black;
  }
}
</style>