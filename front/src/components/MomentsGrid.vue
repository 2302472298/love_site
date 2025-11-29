<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import MomentCard from './MomentCard.vue'
import { momentApi } from '../services/api'

// 定义甜蜜瞬间接口
interface Moment {
  id: number
  imageUrl: string
  title: string
  description: string
  date: string
  aspectRatio: number
}

// 响应式数据
const moments = ref<Moment[]>([])
const loading = ref(true)
const error = ref<string | null>(null)

// 响应式网格配置
const isMobile = ref(false)
const isTablet = ref(false)

// 检测设备类型和性能
const checkDeviceType = () => {
  const width = window.innerWidth
  isMobile.value = width < 768
  isTablet.value = width >= 768 && width < 1024
  
  // 检查网络连接和设备性能（已注释，因为当前未使用）
  // const connection = (navigator as any).connection
  // const deviceMemory = (navigator as any).deviceMemory || 0
  // const hardwareConcurrency = navigator.hardwareConcurrency || 0
  // const isLowPerformance = deviceMemory < 2 || hardwareConcurrency < 2
  // const isSlowConnection = connection && (connection.effectiveType === '2g' || connection.saveData)
  
  // 性能检测结果（已注释，因为当前未使用）
  // const performanceResult = isLowPerformance || isSlowConnection()
}

// 计算网格列数
const gridColumns = computed(() => {
  if (isMobile.value) return 1
  if (isTablet.value) return 2
  return 3
})

// 计算网格间隙
const gridGap = computed(() => {
  if (isMobile.value) return '1rem'
  if (isTablet.value) return '1.5rem'
  return '2rem'
})

// 防抖函数
const debounce = <T extends (...args: any[]) => any>(func: T, wait: number) => {
  let timeout: ReturnType<typeof setTimeout> | null = null
  return (...args: Parameters<T>) => {
    if (timeout) clearTimeout(timeout)
    timeout = setTimeout(() => func(...args), wait)
  }
}

// 格式化日期为YYYY.MM.DD格式
  const formatDate = (dateString: string): string => {
    if (!dateString) return ''
    const date = new Date(dateString)
    if (isNaN(date.getTime())) return ''
    const isoString = date.toISOString()
    if (!isoString) return ''
    const datePart = isoString.split('T')[0]
    return datePart ? datePart.replace(/-/g, '.') : ''
  }

// 从API获取甜蜜瞬间数据
const fetchMoments = async () => {
  try {
    loading.value = true
    error.value = null
    
    const response = await momentApi.getAll()
    
    // 定义后端返回的数据类型
    interface BackendMoment {
      id: number
      image_url: string
      title: string
      date: string
      description?: string
      aspect_ratio?: string | number
    }
    
    // 转换后端数据格式（下划线转驼峰）
    moments.value = response.map((item: BackendMoment) => ({
      id: item.id,
      imageUrl: item.image_url || 'https://picsum.photos/600/800',
      title: item.title,
      description: item.description || '',
      date: formatDate(item.date),
      aspectRatio: parseFloat(String(item.aspect_ratio)) || 0.75 // 默认为4:3比例
    }))
    
    // 获取数据后预加载图片
    preloadImages()
    
  } catch (err) {
    console.error('Failed to fetch moments:', err)
    error.value = '获取甜蜜瞬间数据失败，请稍后重试'
    
    // 提供默认数据作为后备
    moments.value = [
      {
        id: 1,
        imageUrl: 'https://picsum.photos/id/237/600/800',
        title: '海边的约定',
        description: '在海边的日落时分，我们许下了永远在一起的承诺，海浪声见证了我们的爱情。',
        date: '2022.08.15',
        aspectRatio: 0.75
      },
      {
        id: 2,
        imageUrl: 'https://picsum.photos/id/1005/600/800',
        title: '山顶的星空',
        description: '一起爬上山顶看星星，你说每一颗星星都代表我们相爱的每一天。',
        date: '2022.10.01',
        aspectRatio: 0.75
      }
    ]
  } finally {
    loading.value = false
  }
}

// 预加载图片
const preloadImages = () => {
  if (moments.value.length === 0) return
  
  // 只有在可见区域附近的图片才预加载，减少初始加载压力
  let visibleCount = isMobile.value ? 2 : isTablet.value ? 4 : 6
  
  // 在低性能设备上减少预加载数量
  if ((window as any).isLowPerformanceDevice) {
    visibleCount = Math.max(1, Math.floor(visibleCount / 2))
  }
  
  const imagesToPreload = moments.value.slice(0, visibleCount)
  
  imagesToPreload.forEach(moment => {
    const img = new Image()
    // 根据设备类型加载不同尺寸的图片
    let width = isMobile.value ? 300 : isTablet.value ? 400 : 600
    let height = isMobile.value ? 400 : isTablet.value ? 533 : 800
    
    // 在低性能设备上加载更小尺寸的图片
    if ((window as any).isLowPerformanceDevice) {
      width = Math.floor(width * 0.7)
      height = Math.floor(height * 0.7)
    }
    
    // 修改图片URL以适应设备
    // 注意：如果是后端返回的图片URL，可能不需要替换尺寸
    if (moment.imageUrl.includes('/600/800')) {
      const newUrl = moment.imageUrl.replace('/600/800', `/${width}/${height}`)
      img.src = newUrl
    } else {
      img.src = moment.imageUrl
    }
    img.loading = 'lazy'
  })
}

// 处理窗口大小变化
const handleResize = () => {
  const wasMobile = isMobile.value
  const wasTablet = isTablet.value
  
  checkDeviceType()
  
  // 只有在设备类型变化时才重新预加载图片
  if (wasMobile !== isMobile.value || wasTablet !== isTablet.value) {
    preloadImages()
  }
}

// 防抖处理的调整大小事件
const debouncedResize = debounce(handleResize, 100)

// 组件挂载
onMounted(() => {
  checkDeviceType()
  fetchMoments() // 从API获取数据
  
  // 使用passive事件监听器提升性能
  window.addEventListener('resize', debouncedResize, { passive: true })
  
  // 监听滚动事件，实现图片懒加载的进一步优化
  const handleScroll = () => {
    // 可以在这里添加更复杂的滚动加载逻辑
  }
  
  const debouncedScroll = debounce(handleScroll, 200)
  window.addEventListener('scroll', debouncedScroll, { passive: true })
  
  // 清理函数
  onUnmounted(() => {
    window.removeEventListener('scroll', debouncedScroll)
  })
})

// 组件卸载
onUnmounted(() => {
  window.removeEventListener('resize', debouncedResize)
})
</script>

<template>
  <div>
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
        @click="fetchMoments"
        class="px-6 py-2 bg-primary hover:bg-primary/80 text-white rounded-md transition-colors"
      >
        重试
      </button>
    </div>
    
    <!-- 无数据状态 -->
    <div v-else-if="moments.length === 0" class="text-center py-16">
      <p class="text-white/70">暂无甜蜜瞬间数据</p>
    </div>
    
    <!-- 甜蜜瞬间网格 -->
    <div v-else
      class="moments-grid-container"
      :style="{
        'display': 'grid',
        'grid-template-columns': `repeat(${gridColumns}, 1fr)`,
        'gap': gridGap
      }"
    >
      <MomentCard 
        v-for="(moment, index) in moments" 
        :key="moment.id"
        :image-url="moment.imageUrl"
        :title="moment.title"
        :description="moment.description"
        :date="moment.date"
        :aspect-ratio="moment.aspectRatio"
        :is-mobile="isMobile"
        :animation-delay="index * 0.1"
      />
    </div>
  </div>
</template>

<style scoped>
.moments-grid-container {
  width: 100%;
  /* 性能优化 */
  will-change: grid-template-columns, gap;
  /* 硬件加速 */
  transform: translateZ(0);
}

/* 移动设备优化 */
@media (max-width: 768px) {
  .moments-grid-container {
    gap: 1rem !important;
  }
}

/* 减少动画偏好设置 */
@media (prefers-reduced-motion: reduce) {
  .moments-grid-container {
    will-change: auto;
    transition: none !important;
  }
}

/* 高对比度模式支持 */
@media (prefers-contrast: high) {
  .moments-grid-container {
    gap: 1.5rem !important;
  }
}
</style>