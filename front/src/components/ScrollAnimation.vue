<script setup lang="ts">
import { ref, onMounted, onUnmounted, computed, nextTick } from 'vue'

// Props
interface Props {
  delay?: number
  duration?: number
  offset?: number
  animation?: 'fade-up' | 'fade-down' | 'fade-left' | 'fade-right' | 'scale'
  once?: boolean
  disabled?: boolean // 是否禁用动画（用于性能优化）
}

const props = withDefaults(defineProps<Props>(), {
  delay: 0,
  duration: 800,
  offset: 100,
  animation: 'fade-up',
  once: true,
  disabled: false
})

// 状态
const isVisible = ref(false)
const element = ref<HTMLElement | null>(null)
const hasAnimated = ref(false)

// 检测是否是移动设备
const isMobile = computed(() => 
  window.innerWidth < 768 || 
  navigator.userAgent.match(/Mobile|iP(hone|od)|Android|BlackBerry|IEMobile|Kindle|Silk-Accelerated|(hpw|web)OS|Opera M(obi|ini)/)
)

// 检测设备性能（简化版）
const isLowPerformance = computed(() => {
  // 检查设备内存和核心数
  const deviceMemory = (navigator as any).deviceMemory || 4
  const hardwareConcurrency = navigator.hardwareConcurrency || 4
  const connection = (navigator as any).connection
  
  // 如果设备内存小于2GB或核心数小于2，或网络为2G，认为是低性能设备
  return deviceMemory < 2 || hardwareConcurrency < 2 || 
         (connection && (connection.effectiveType === '2g' || connection.saveData))
})

// 检测是否应减少动画
const prefersReducedMotion = computed(() => 
  (window as any).matchMedia?.('(prefers-reduced-motion: reduce)').matches || false
)

// 是否应该使用动画
const shouldUseAnimation = computed(() => 
  !props.disabled && !prefersReducedMotion.value && !isLowPerformance.value
)

// 计算样式
const animationStyle = computed(() => {
  const baseStyle: any = {
    transitionDelay: `${props.delay}ms`
  }
  
  // 移动设备上缩短动画时长以提升性能
  if (isMobile.value) {
    baseStyle.transitionDuration = `${Math.min(props.duration, 600)}ms`
  } else {
    baseStyle.transitionDuration = `${props.duration}ms`
  }
  
  // 启用硬件加速
  if (!isVisible.value) {
    baseStyle.willChange = 'transform, opacity'
  }
  
  return baseStyle
})

// 防抖函数
const debounce = <T extends (...args: any[]) => any>(func: T, wait: number) => {
  let timeout: ReturnType<typeof setTimeout> | null = null
  return (...args: Parameters<T>) => {
    if (timeout) clearTimeout(timeout)
    timeout = setTimeout(() => func(...args), wait)
  }
}

// 创建 Intersection Observer 实例
let observer: IntersectionObserver | null = null

try {
  observer = new IntersectionObserver((entries) => {
    if (!shouldUseAnimation.value || (props.once && hasAnimated.value)) return
    
    entries.forEach(entry => {
      if (entry.target === element.value) {
        const isIntersecting = entry.isIntersecting
        
        if (isIntersecting && !isVisible.value) {
          nextTick(() => {
            isVisible.value = true
            hasAnimated.value = true
          })
          
          // 如果只执行一次，停止观察
          if (props.once && observer) {
            observer.unobserve(entry.target)
          }
        } else if (!isIntersecting && !props.once && isVisible.value) {
          isVisible.value = false
        }
      }
    })
  }, {
    threshold: [0, 0.1, 0.5, 0.8, 1.0],
    rootMargin: `${props.offset}px`
  })
} catch (error) {
  console.error('Error creating IntersectionObserver:', error)
  // 如果创建观察器失败，直接显示内容
  isVisible.value = true
}

// 监听滚动事件（保留作为备选方案）
const handleScroll = () => {
  try {
    if (!element.value || !shouldUseAnimation.value || (props.once && hasAnimated.value)) return
    
    const rect = element.value.getBoundingClientRect()
    // 移动设备上使用较小的偏移量
    const adjustedOffset = isMobile.value ? 50 : props.offset
    const isElementVisible = rect.top <= window.innerHeight - adjustedOffset
    
    if (isElementVisible && !isVisible.value) {
      nextTick(() => {
        isVisible.value = true
        hasAnimated.value = true
      })
      
      // 如果只执行一次，移除监听器
      if (props.once) {
        window.removeEventListener('scroll', debouncedScroll)
      }
    } else if (!isElementVisible && !props.once && isVisible.value) {
      isVisible.value = false
    }
  } catch (error) {
    console.error('Error in scroll handler:', error)
    // 出错时直接显示内容
    isVisible.value = true
  }
}

// 防抖处理的滚动事件
const debouncedScroll = debounce(handleScroll, 50)

// 初始化检查
const initCheck = () => {
  // 如果不使用动画，直接显示内容
  if (!shouldUseAnimation.value) {
    isVisible.value = true
    return
  }
  
  // 立即检查一次
  handleScroll()
}

// 组件挂载
onMounted(() => {
  nextTick(() => {
    try {
      // 尝试使用 Intersection Observer（如果支持）
      if ('IntersectionObserver' in window && observer) {
        if (element.value && shouldUseAnimation.value) {
          observer.observe(element.value)
        }
      } else {
        // 如果不支持 Intersection Observer，回退到滚动事件监听
        initCheck()
        
        // 仅在启用动画时添加监听器
        if (shouldUseAnimation.value) {
          // 使用passive提升滚动性能
          window.addEventListener('scroll', debouncedScroll, { passive: true })
          window.addEventListener('resize', debouncedScroll, { passive: true })
          window.addEventListener('orientationchange', debouncedScroll, { passive: true })
        }
      }
      
      // 监听动画偏好变化
      const mediaQuery = (window as any).matchMedia?.('(prefers-reduced-motion: reduce)')
      if (mediaQuery?.addEventListener) {
        mediaQuery.addEventListener('change', () => {
          // 重新检查动画设置
          if (element.value) {
            if (shouldUseAnimation.value) {
              // 如果启用了动画且支持 Intersection Observer，则开始观察
              if ('IntersectionObserver' in window && observer) {
                observer.observe(element.value)
              } else {
                // 否则使用滚动事件
                window.addEventListener('scroll', debouncedScroll, { passive: true })
              }
            } else {
              // 如果禁用了动画，停止观察并直接显示内容
              if ('IntersectionObserver' in window && observer) {
                observer.unobserve(element.value)
              } else {
                window.removeEventListener('scroll', debouncedScroll)
              }
              isVisible.value = true
            }
          }
        }, { passive: true })
      }
    } catch (error) {
      console.error('Error during component mount:', error)
      // 出错时直接显示内容
      isVisible.value = true
    }
  })
})

// 组件卸载时清理事件监听器
onUnmounted(() => {
  try {
    // 清理 Intersection Observer
    if ('IntersectionObserver' in window && element.value && observer) {
      observer.disconnect()
    }
  } catch (error) {
    console.error('Error disconnecting IntersectionObserver:', error)
  }
  
  try {
    // 清理滚动事件监听器
    window.removeEventListener('scroll', debouncedScroll)
    window.removeEventListener('resize', debouncedScroll)
    window.removeEventListener('orientationchange', debouncedScroll)
  } catch (error) {
    console.error('Error removing event listeners:', error)
  }
  
  // 注意：debounce函数内部已经处理了定时器的清理，不需要额外的清理操作
})
</script>

<template>
  <div
    ref="element"
    class="overflow-hidden"
    :class="{
      // 仅在启用动画时应用过渡效果
      'opacity-0 transform transition-all': shouldUseAnimation,
      'opacity-100': !shouldUseAnimation || isVisible,
      'transform-none transition-all ease-out': shouldUseAnimation && isVisible,
      'translate-y-10': shouldUseAnimation && !isVisible && animation === 'fade-up',
      '-translate-y-10': shouldUseAnimation && !isVisible && animation === 'fade-down',
      '-translate-x-10': shouldUseAnimation && !isVisible && animation === 'fade-left',
      'translate-x-10': shouldUseAnimation && !isVisible && animation === 'fade-right',
      'scale-95': shouldUseAnimation && !isVisible && animation === 'scale'
    }"
    :style="animationStyle"
  >
    <slot></slot>
  </div>
</template>

<style scoped>
/* 基础动画样式 */
.overflow-hidden {
  overflow: hidden;
}

/* 确保过渡效果平滑 */
.transition-all {
  transition-property: all;
  transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);
  /* 性能优化 */
  backface-visibility: hidden;
  -webkit-backface-visibility: hidden;
  /* 启用硬件加速 */
  transform: translateZ(0);
  -webkit-transform: translateZ(0);
}

.ease-out {
  transition-timing-function: cubic-bezier(0, 0, 0.2, 1);
}

/* 移动设备优化 */
@media (max-width: 640px) {
  .translate-y-10 {
    transform: translateY(5px);
  }
  
  .-translate-y-10 {
    transform: translateY(-5px);
  }
  
  .-translate-x-10,
  .translate-x-10 {
    transform: translateX(5px);
  }
  
  .scale-95 {
    transform: scale(0.98);
  }
  
  /* 移动设备上禁用一些性能密集型效果 */
  .transition-all {
    transition-property: opacity, transform;
    /* 减少重排 */
    contain: layout style;
  }
}

/* 平板设备优化 */
@media (max-width: 768px) {
  .transition-all {
    /* 减少动画复杂度 */
    transition-property: opacity, transform;
  }
}

/* 减少动画偏好设置 */
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto;
  }
  
  .transition-all {
    transition: none !important;
  }
  
  .opacity-0 {
    opacity: 1 !important;
  }
  
  .transform {
    transform: none !important;
  }
}

/* 高对比度模式支持 */
@media (prefers-contrast: high) {
  .transition-all {
    transition-property: opacity, transform, color, background-color;
  }
}
</style>