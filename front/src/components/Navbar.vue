<script setup lang="ts">
import { ref, onMounted, onUnmounted, watch } from 'vue'

// 导航链接数据
const navLinks = [
  { name: '首页', href: '#home' },
  { name: '我们的故事', href: '#story' },
  { name: '甜蜜瞬间', href: '#moments' },
  { name: '重要日期', href: '#countdown' },
  { name: '记忆画廊', href: '#gallery' }
]

// 导航栏状态
const isScrolled = ref(false)
const isMenuOpen = ref(false)
const isMobile = ref(false)
const lastScrollY = ref(0)
const hideNav = ref(false)
const currentHash = ref(window.location.hash)

// 检测是否是移动设备
const checkIfMobile = () => {
  try {
    isMobile.value = window.innerWidth < 768
  } catch (error) {
    console.error('Error checking mobile device:', error)
    // 默认设置为非移动设备
    isMobile.value = false
  }
}

// 防抖函数
const debounce = <T extends (...args: any[]) => any>(func: T, wait: number) => {
  let timeout: ReturnType<typeof setTimeout> | null = null
  return (...args: Parameters<T>) => {
    if (timeout) clearTimeout(timeout)
    timeout = setTimeout(() => func(...args), wait)
  }
}

// 处理滚动事件，改变导航栏样式
const handleScroll = () => {
  try {
    const currentScrollY = window.scrollY
    
    // 更新滚动状态
    isScrolled.value = currentScrollY > 50
    
    // 移动设备上实现导航栏自动隐藏/显示
    if (isMobile.value) {
      // 向下滚动时隐藏导航栏，向上滚动时显示
      if (currentScrollY > lastScrollY.value && currentScrollY > 100) {
        hideNav.value = true
      } else {
        hideNav.value = false
      }
    }
    
    lastScrollY.value = currentScrollY
  } catch (error) {
    console.error('Error handling scroll event:', error)
  }
}

// 防抖处理的滚动事件
const debouncedScroll = debounce(handleScroll, 10)

// 切换菜单
const toggleMenu = () => {
  try {
    isMenuOpen.value = !isMenuOpen.value
    
    // 阻止背景滚动
    if (isMenuOpen.value) {
      document.body.style.overflow = 'hidden'
    } else {
      document.body.style.overflow = ''
    }
  } catch (error) {
    console.error('Error toggling menu:', error)
    // 确保在出错时重置body样式
    document.body.style.overflow = ''
  }
}

// 关闭菜单
const closeMenu = () => {
  try {
    isMenuOpen.value = false
    document.body.style.overflow = ''
  } catch (error) {
    console.error('Error closing menu:', error)
    // 确保在出错时重置body样式
    document.body.style.overflow = ''
  }
}

// 滚动到指定部分
const scrollToSection = (href: string) => {
  try {
    const element = document.querySelector(href)
    if (element instanceof HTMLElement) {
      // 使用requestAnimationFrame优化滚动性能
      window.requestAnimationFrame(() => {
        window.scrollTo({
          top: element.offsetTop - (isMobile.value ? 60 : 80), // 移动端使用更小的偏移
          behavior: 'smooth'
        })
      })
    } else {
      console.warn(`Element with selector '${href}' not found`)
    }
  } catch (error) {
    console.error('Error scrolling to section:', error)
  } finally {
    // 确保菜单关闭
    closeMenu()
  }
}

// 监听菜单状态变化，添加无障碍支持
watch(isMenuOpen, (newVal) => {
  if (newVal) {
    // 菜单打开时，将焦点设置到第一个菜单项
    setTimeout(() => {
      const firstMenuItem = document.querySelector('.nav-link')
      if (firstMenuItem instanceof HTMLElement) {
        firstMenuItem.focus()
      }
    }, 100)
  }
})

// 处理窗口大小变化
const handleResize = () => {
  try {
    checkIfMobile()
    // 如果调整为桌面尺寸，关闭移动菜单
    if (!isMobile.value && isMenuOpen.value) {
      closeMenu()
    }
  } catch (error) {
    console.error('Error handling resize:', error)
    // 确保在出错时关闭菜单
    if (isMenuOpen.value) {
      closeMenu()
    }
  }
}

// 防抖处理的调整大小事件
const debouncedResize = debounce(handleResize, 100)

// 组件挂载时添加监听
onMounted(() => {
  checkIfMobile()
  handleScroll() // 初始检查
  
  // 使用passive事件监听器提升性能
  window.addEventListener('scroll', debouncedScroll, { passive: true })
  window.addEventListener('resize', debouncedResize)
  
  // 监听hash变化
  const handleHashChange = () => {
    currentHash.value = window.location.hash
  }
  
  window.addEventListener('hashchange', handleHashChange)
  
  // 监听键盘事件用于关闭菜单
  window.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && isMenuOpen.value) {
      closeMenu()
    }
  })
  
  // 设置初始hash值
  currentHash.value = window.location.hash
})

// 组件卸载时移除监听
onUnmounted(() => {
  window.removeEventListener('scroll', debouncedScroll)
  window.removeEventListener('resize', debouncedResize)
  window.removeEventListener('hashchange', () => {
    currentHash.value = window.location.hash
  })
  document.body.style.overflow = '' // 清理样式
})

// 暴露方法给父组件
defineExpose({
  scrollToSection
})
</script>

<template>
  <header 
    id="navbar" 
    class="fixed w-full z-50 transition-all duration-500"
    :class="{ 
      'bg-dark/80 backdrop-blur-md shadow-lg py-2': isScrolled,
      'py-4': !isScrolled,
      '-translate-y-full': hideNav
    }"
    aria-label="主导航"
  >
    <div class="container mx-auto px-4 flex justify-between items-center">
      <!-- Logo -->
      <a href="#home" class="flex items-center space-x-2" @click.prevent="scrollToSection('#home')">
        <div class="w-10 h-10 rounded-full bg-primary flex items-center justify-center animate-pulse-slow">
          <i class="fas fa-heart text-white text-xl"></i>
        </div>
        <span class="font-orbitron font-bold text-2xl text-white text-shadow">星际之恋</span>
      </a>
      
      <!-- 桌面导航 -->
      <nav v-if="!isMobile" class="flex items-center space-x-8 mr-[5%]">
        <a 
          v-for="link in navLinks" 
          :key="link.href"
          :href="link.href" 
          class="font-orbitron text-white hover:text-primary transition-colors duration-300 nav-link"
          @click.prevent="scrollToSection(link.href)"
          :class="{ 'text-primary': currentHash === link.href }"
          :aria-current="currentHash === link.href ? 'page' : undefined"
        >{{ link.name }}</a>
      </nav>
      
      <!-- 移动端菜单按钮 -->
      <button 
        v-else
        id="menu-toggle" 
        class="text-white text-2xl focus:outline-none"
        @click="toggleMenu"
        :aria-expanded="isMenuOpen"
        aria-label="打开菜单"
      >
        <i class="fas" :class="isMenuOpen ? 'fa-times' : 'fa-bars'"></i>
      </button>
    </div>
    
    <!-- 移动端导航菜单 -->
    <div 
      id="mobile-menu" 
      class="md:hidden bg-dark/95 backdrop-blur-md absolute w-full"
      :class="{ 'hidden': !isMenuOpen }"
      :aria-hidden="!isMenuOpen"
    >
      <!-- 背景遮罩 -->
      <div 
        class="fixed inset-0 bg-black/50 z-40" 
        @click="closeMenu"
        v-if="isMenuOpen"
        aria-hidden="true"
      ></div>
      
      <!-- 菜单内容 -->
      <div class="container mx-auto px-4 py-4 flex flex-col space-y-4">
        <a 
          v-for="link in navLinks" 
          :key="link.href"
          :href="link.href" 
          class="font-orbitron text-white hover:text-primary py-2 transition-colors duration-300"
          @click.prevent="scrollToSection(link.href)"
          :class="{ 'text-primary': currentHash === link.href }"
          :aria-current="currentHash === link.href ? 'page' : undefined"
        >{{ link.name }}</a>
      </div>
    </div>
  </header>
</template>

<style scoped>
/* 导航栏样式增强 */
header {
  /* 性能优化 */
  will-change: background-color, transform;
  /* 硬件加速 */
  transform: translateZ(0);
}

/* 导航链接样式优化 */
.nav-link {
  position: relative;
  display: inline-block;
  text-decoration: none !important;
}

.nav-link:focus {
  outline: 2px solid var(--primary-color, #ff69b4);
  outline-offset: 2px;
  border-radius: 2px;
}

/* 确保所有a标签没有下划线 */
nav a {
  text-decoration: none !important;
}

/* 移动导航菜单优化 */
#mobile-menu {
  transition: transform 0.3s ease;
  transform: translateX(0);
}

#mobile-menu:not(.hidden) {
  z-index: 50;
}

/* 触摸设备优化 */
@media (hover: none) and (pointer: coarse) {
  .nav-link:active {
    transform: scale(0.95);
  }
}

/* 减少动画偏好设置 */
@media (prefers-reduced-motion: reduce) {
  header,
  #mobile-menu {
    transition: none !important;
  }
}
</style>