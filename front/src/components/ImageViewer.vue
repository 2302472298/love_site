<script setup lang="ts">
import { onMounted, onUnmounted, ref } from 'vue'

// 组件属性
interface Props {
  visible: boolean
  imageUrl: string
  title: string
}

defineProps<Props>()

// 定义事件
const emit = defineEmits<{
  close: []
}>()

// 状态
const isLoading = ref(true)
const hasError = ref(false)

// 关闭查看器
const closeViewer = () => {
  emit('close')
}

// 处理键盘事件
const handleKeydown = (e: KeyboardEvent) => {
  // 防止在输入框中按ESC键关闭查看器
  if (e.key === 'Escape' && e.target === document.body) {
    closeViewer()
  }
}

// 处理点击外部关闭
const handleOutsideClick = (e: Event) => {
  const target = e.target as HTMLElement
  if (target.classList.contains('viewer-overlay')) {
    closeViewer()
  }
}

// 图片加载处理
const handleImageLoad = () => {
  isLoading.value = false
}

// 图片错误处理
const handleImageError = () => {
  isLoading.value = false
  hasError.value = true
}

// 检查设备性能（已注释，因为当前未使用）
// const isLowPerformanceDevice = () => {
//   const connection = (navigator as any).connection
//   return (navigator as any).deviceMemory < 2 || 
//          navigator.hardwareConcurrency < 2 ||
//          (connection && (connection.effectiveType === '2g' || connection.saveData))
// }

onMounted(() => {
  document.addEventListener('keydown', handleKeydown)
  // 防止背景滚动
  document.body.style.overflow = 'hidden'
  // 防止在移动设备上出现地址栏
  if (window.innerWidth < 768) {
    document.body.style.position = 'fixed'
    document.body.style.top = `-${window.scrollY}px`
    document.body.style.width = '100%'
  }
})

onUnmounted(() => {
  document.removeEventListener('keydown', handleKeydown)
  // 恢复背景滚动
  document.body.style.overflow = ''
  // 恢复移动设备上的位置
  if (window.innerWidth < 768) {
    const scrollY = document.body.style.top
    document.body.style.position = ''
    document.body.style.top = ''
    document.body.style.width = ''
    if (scrollY) {
      window.scrollTo(0, parseInt(scrollY || '0') * -1)
    }
  }
})
</script>

<template>
  <Transition name="viewer">
    <div 
      v-if="visible" 
      class="viewer-overlay fixed inset-0 bg-black/90 backdrop-blur-sm z-50 flex items-center justify-center p-4"
      @click="handleOutsideClick"
    >
      <!-- 关闭按钮 -->
      <button 
        class="absolute top-6 right-6 w-10 h-10 rounded-full bg-dark/50 backdrop-blur-md flex items-center justify-center text-white hover:bg-primary/70 transition-colors duration-300 z-10"
        @click="closeViewer"
        aria-label="关闭"
      >
        <i class="fas fa-times"></i>
      </button>
      
      <!-- 图片容器 -->
      <div class="relative max-w-7xl w-full max-h-[90vh] flex flex-col items-center">
        <!-- 加载状态 -->
        <div v-if="isLoading" class="flex items-center justify-center h-[80vh]">
          <div class="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-primary"></div>
        </div>
        
        <!-- 错误状态 -->
        <div v-else-if="hasError" class="flex flex-col items-center justify-center h-[80vh] text-center p-4">
          <i class="fas fa-exclamation-triangle text-4xl text-red-500 mb-4"></i>
          <h3 class="font-orbitron text-xl text-white mb-2">图片加载失败</h3>
          <p class="text-gray-300 mb-4">无法加载图片，请稍后重试</p>
          <button 
            class="px-4 py-2 bg-primary rounded-full text-white hover:bg-primary/80 transition-colors"
            @click="closeViewer"
          >
            关闭
          </button>
        </div>
        
        <!-- 图片 -->
        <div v-else class="max-h-[80vh] overflow-hidden">
          <img 
            :src="imageUrl" 
            :alt="title"
            class="max-w-full max-h-[80vh] object-contain rounded-lg shadow-2xl"
            @load="handleImageLoad"
            @error="handleImageError"
          />
        </div>
        
        <!-- 图片标题 -->
        <h3 class="font-orbitron font-bold text-xl text-white mt-6 text-shadow">
          {{ title }}
        </h3>
      </div>
    </div>
  </Transition>
</template>

<style scoped>
/* 过渡动画 */
.viewer-enter-active,
.viewer-leave-active {
  transition: opacity 0.3s ease;
}

.viewer-enter-from,
.viewer-leave-to {
  opacity: 0;
}

.viewer-enter-active img,
.viewer-leave-active img {
  transition: transform 0.3s ease;
}

.viewer-enter-from img {
  transform: scale(0.8);
}

.viewer-leave-to img {
  transform: scale(0.8);
}
</style>