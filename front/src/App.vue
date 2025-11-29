<script setup lang="ts">
// 导入通用组件
import StarryBackground from './components/StarryBackground.vue'
import Navbar from './components/Navbar.vue'
import Footer from './components/Footer.vue'
import ScrollAnimation from './components/ScrollAnimation.vue'

// 导入核心页面组件
import StoryTimeline from './components/StoryTimeline.vue'
import MomentsGrid from './components/MomentsGrid.vue'
import StoryModule from './components/StoryModule.vue'

// 导入重要功能模块
import CountdownDisplay from './components/CountdownDisplay.vue'
import MemoryGallery from './components/MemoryGallery.vue'
import LoveCounter from './components/LoveCounter.vue'
import MessageBoard from './components/MessageBoard.vue'
import LikeButton from './components/LikeButton.vue'
import { onMounted } from 'vue'

// 滚动到指定部分
const scrollToSection = (id: string) => {
  try {
    const element = document.getElementById(id)
    if (element) {
      element.scrollIntoView({ behavior: 'smooth' });
    } else {
      console.warn(`Element with ID '${id}' not found`)
    }
  } catch (error) {
    console.error('Error scrolling to section:', error)
  }
}

// 处理页面加载时的hash路由
const handleInitialHash = () => {
  // 等待DOM渲染完成后再执行
  setTimeout(() => {
    if (window.location.hash) {
      const hash = window.location.hash.substring(1); // 移除#
      scrollToSection(hash);
    }
  }, 100);
}

// 监听hash变化
const handleHashChange = () => {
  if (window.location.hash) {
    const hash = window.location.hash.substring(1); // 移除#
    scrollToSection(hash);
  }
}

onMounted(() => {
  // 处理初始hash
  handleInitialHash();
  
  // 监听hash变化
  window.addEventListener('hashchange', handleHashChange);
});

// 在组件卸载时移除事件监听器
// 注意：在Vue 3的组合式API中，通常不需要手动清理全局事件监听器，因为Vue会在组件卸载时自动处理
// 但如果需要，可以在onUnmounted钩子中添加相应的清理逻辑
</script>

<template>
  <div class="h-screen overflow-hidden bg-gradient-to-b from-dark to-dark-blue relative">
    <!-- 星空背景 -->
    <StarryBackground />
    
    <!-- 导航栏 -->
    <Navbar ref="navbar" />
    
    <!-- 主内容区域 -->
    <main class="pt-24 pb-12 md:pt-28 md:pb-16 h-[calc(100vh-120px)] overflow-y-auto">
      <!-- Hero区域 -->
      <section id="home" class="h-full flex items-center justify-center relative max-w-full mx-auto">
        <div class="container mx-auto px-4 text-center">
          <ScrollAnimation animation="fade-up" :duration="1000">
            <h1 class="font-orbitron font-bold text-4xl md:text-6xl lg:text-7xl text-white mb-4 text-shadow animate-fade-in">
              星际<span class="text-primary">之恋</span>
            </h1>
          </ScrollAnimation>
          
          <ScrollAnimation animation="fade-up" :duration="1000" :delay="200">
            <p class="font-inter text-white/80 text-lg md:text-xl mb-8 max-w-2xl mx-auto">
              在浩瀚的宇宙中，我们相遇、相知、相爱。这是我们的爱情故事，记录着每一个美好的瞬间。
            </p>
          </ScrollAnimation>
          
          <ScrollAnimation animation="fade-up" :duration="1000" :delay="300">
            <LoveCounter />
          </ScrollAnimation>
          
          <ScrollAnimation animation="fade-up" :duration="1000" :delay="500">
            <div class="flex flex-col sm:flex-row justify-center gap-4 mb-12">
              <a 
                href="#story" 
                class="btn-primary px-8 py-3 rounded-full text-white font-bold transition-all duration-300 transform hover:scale-105"
                @click.prevent="scrollToSection('story')"
              >
                探索我们的故事
              </a>
              <a 
                href="#gallery" 
                class="btn-secondary px-8 py-3 rounded-full text-white font-bold transition-all duration-300 transform hover:scale-105"
                @click.prevent="scrollToSection('gallery')"
              >
                浏览记忆画廊
              </a>
            </div>
          </ScrollAnimation>
          
          <!-- 首页互动元素 -->
          <ScrollAnimation animation="fade-up" :duration="1000" :delay="700">
            <div class="flex flex-wrap justify-center gap-8 mt-8">
              <div class="text-center">
                <LikeButton 
                  :contentId="1" 
                  contentType="story" 
                  size="large"
                  :initialIsLiked="false"
                  :initialCount="128"
                />
                <p class="text-white/70 mt-2">给我们的爱情点赞</p>
              </div>

              <div class="text-center">
                <button 
                  class="btn-secondary px-5 py-2 rounded-full text-lg font-bold" 
                  @click="scrollToSection('messages')"
                >
                  <i class="fas fa-comment-dots mr-2"></i>写下你的祝福
                </button>
              </div>
            </div>
          </ScrollAnimation>
          
          <!-- 滚动提示 -->
          <ScrollAnimation animation="fade-up" :duration="1000" :delay="600">
            <div class="absolute bottom-10 left-1/2 transform -translate-x-1/2 animate-bounce">
              <i class="fas fa-chevron-down text-white/70 text-2xl"></i>
            </div>
          </ScrollAnimation>
        </div>
      </section>
      
      <!-- 我们的故事 -->
      <section id="story" class="py-20">
          <div class="container mx-auto px-4">
            <!-- 故事模块 - 精美的故事卡片和视觉效果 -->
            <ScrollAnimation animation="fade-up">
              <StoryModule />
            </ScrollAnimation>
            
            <!-- 故事时间线 -->
            <ScrollAnimation animation="fade-up" :delay="400">
              <div class="mt-24">
                <StoryTimeline />
              </div>
            </ScrollAnimation>
          </div>
        </section>
      
      <!-- 甜蜜瞬间 -->
      <section id="moments" class="py-20 bg-dark/30">
          <div class="container mx-auto px-4">
            <ScrollAnimation animation="fade-up">
              <h2 class="font-orbitron font-bold text-3xl md:text-4xl text-white text-center mb-16 text-shadow">
                甜蜜<span class="text-primary">瞬间</span>
              </h2>
            </ScrollAnimation>
            
            <!-- 甜蜜瞬间网格 -->
            <ScrollAnimation animation="fade-up" :delay="200">
              <MomentsGrid />
            </ScrollAnimation>
          </div>
        </section>
      
      <!-- 重要日期 -->
      <section id="countdown" class="py-20">
          <div class="container mx-auto px-4">
            <ScrollAnimation animation="fade-up">
              <h2 class="font-orbitron font-bold text-3xl md:text-4xl text-white text-center mb-16 text-shadow">
                重要<span class="text-primary">日期</span>
              </h2>
            </ScrollAnimation>
            
            <!-- 倒计时显示组件（从API获取数据） -->
            <ScrollAnimation animation="fade-up" :delay="200">
              <div class="w-full">
                <CountdownDisplay />
              </div>
            </ScrollAnimation>
          </div>
        </section>
        
        <!-- 爱的留言板 -->
        <section id="messages" class="py-20 bg-dark/30">
          <div class="container mx-auto px-4">
            <ScrollAnimation animation="fade-up">
              <h2 class="font-orbitron font-bold text-3xl md:text-4xl text-white text-center mb-4 text-shadow">
                爱的<span class="text-primary">留言板</span>
              </h2>
            </ScrollAnimation>
            <ScrollAnimation animation="fade-up" :delay="200">
              <p class="text-white/70 text-center mb-16 max-w-2xl mx-auto">
                分享你的祝福，见证我们的爱情
              </p>
            </ScrollAnimation>
            
            <ScrollAnimation animation="fade-up" :delay="400">
              <MessageBoard />
            </ScrollAnimation>
          </div>
        </section>
      
      <!-- 记忆画廊 -->
      <section id="gallery" class="py-20 bg-dark/30">
          <div class="container mx-auto px-4">
            <ScrollAnimation animation="fade-up">
              <h2 class="font-orbitron font-bold text-3xl md:text-4xl text-white text-center mb-8 text-shadow">
                记忆<span class="text-primary">画廊</span>
              </h2>
            </ScrollAnimation>
            <ScrollAnimation animation="fade-up" :delay="200">
              <p class="text-white/70 text-center mb-16 max-w-2xl mx-auto">
                每一张照片都承载着我们共同的回忆，记录着生活中的美好点滴。
              </p>
            </ScrollAnimation>
            
            <!-- 记忆画廊 -->
            <ScrollAnimation animation="fade-up" :delay="400">
              <MemoryGallery />
            </ScrollAnimation>
          </div>
        </section>
    </main>
    
    <!-- 页脚 -->
    <Footer />
  </div>
</template>

<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Orbitron:wght@400;500;600;700&display=swap');
@reference "tailwindcss";

@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  html {
    @apply scroll-smooth;
    scroll-behavior: smooth;
  }
  body {
    font-family: 'Inter', sans-serif;
    background-color: #0a0a16;
    color: #f8f9fa;
    @apply overflow-x-hidden;
    background-attachment: fixed;
  }

  h1, h2, h3, h4, h5, h6 {
    font-family: 'Orbitron', sans-serif;
  }

  .text-shadow {
    text-shadow: 0 2px 4px rgba(0, 0, 0, 0.5), 0 0 10px rgba(147, 51, 234, 0.3);
  }

  .text-shadow-lg {
    text-shadow: 0 4px 8px rgba(0, 0, 0, 0.5), 0 2px 4px rgba(0, 0, 0, 0.3);
  }

  /* 发光文本 */
  .text-glow {
    text-shadow: 0 0 5px rgba(147, 51, 234, 0.5), 0 0 10px rgba(147, 51, 234, 0.5), 0 0 20px rgba(147, 51, 234, 0.3);
  }

  .bg-grid {
    background-image: radial-gradient(rgba(255, 255, 255, 0.1) 1px, transparent 1px);
    background-size: 30px 30px;
    animation: grid-move 60s linear infinite;
  }

  /* 渐变背景 */
  .bg-gradient-love {
    background: linear-gradient(135deg, #0f172a, #1e1b4b, #2d1b69, #4338ca);
    background-size: 300% 300%;
    animation: gradient-animation 15s ease infinite;
  }

  .backface-hidden {
    backface-visibility: hidden;
  }

  .perspective {
    perspective: 1000px;
  }

  .clip-path-slant {
    clip-path: polygon(0 0, 100% 5%, 100% 100%, 0 95%);
  }
}

@layer components {
  .btn-primary {
    @apply px-8 py-3 text-white rounded-full transition-all duration-300 transform hover:scale-105 active:scale-95;
    background-color: #ff007f;
    border: none;
    position: relative;
    overflow: hidden;
    font-family: 'Orbitron', sans-serif;
  }

  .btn-primary:hover {
    background-color: #cc0066;
    box-shadow: 0 10px 25px rgba(255, 0, 127, 0.3);
  }

  .btn-primary::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: linear-gradient(45deg, #ff007f, #00f0ff);
    opacity: 0;
    transition: opacity 0.3s ease;
    border-radius: inherit;
    z-index: -1;
  }

  .btn-primary:hover::before {
    opacity: 0.3;
  }

  .btn-secondary {
    @apply px-8 py-3 bg-transparent border-2 text-white rounded-full transition-all duration-300 transform hover:scale-105 active:scale-95;
    border-color: rgba(255, 255, 255, 0.5);
    position: relative;
    overflow: hidden;
    font-family: 'Orbitron', sans-serif;
  }

  .btn-secondary:hover {
    border-color: rgba(255, 0, 127, 0.8);
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.5);
  }

  .btn-secondary::before {
    content: '';
    position: absolute;
    top: 50%;
    left: 50%;
    width: 0;
    height: 0;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.2);
    transform: translate(-50%, -50%);
    transition: width 0.6s, height 0.6s;
  }

  .btn-secondary:hover::before {
    width: 300px;
    height: 300px;
  }

  .hero-title {
    @apply text-[clamp(1.8rem,5vw,3rem)] font-bold mb-4 text-white;
    font-family: 'Orbitron', sans-serif;
  }

  .section-subtitle {
    @apply text-gray-400 max-w-2xl mx-auto;
  }

  .section-divider {
    @apply w-24 h-1 mx-auto mb-6;
  }
}

/* 自定义动画 */
@layer utilities {
  /* 脉冲动画 */
  .animate-pulse-slow {
    animation: pulse 4s cubic-bezier(0.4, 0, 0.6, 1) infinite;
  }
  
  /* 悬浮动画 */
  .animate-float {
    animation: float 6s ease-in-out infinite;
  }
  
  /* 发光动画 */
  .animate-glow {
    animation: glow 2s ease-in-out infinite alternate;
  }
  
  /* 淡入动画 */
  .animate-fade-in {
    animation: fade-in 1s ease-out;
  }
  
  /* 平滑缩放 */
  .scale-hover {
    @apply transition-transform duration-300 hover:scale-105;
  }
  
  /* 卡片悬停效果 */
  .card-hover {
    @apply transition-all duration-300 hover:shadow-xl hover:-translate-y-1;
  }
  
  .card-hover:hover {
    box-shadow: 0 20px 25px -5px rgba(255, 0, 127, 0.2), 0 10px 10px -5px rgba(255, 0, 127, 0.1);
  }
  
  /* 文字渐变 */
  .text-gradient.gradient-text {
    @apply bg-clip-text text-transparent;
    background-image: linear-gradient(to right, #ff007f, #00f0ff);
  }
}

/* 动画关键帧 */
@keyframes pulse {
  0%, 100% {
    opacity: 1;
  }
  50% {
    opacity: 0.7;
  }
}

@keyframes float {
  0%, 100% {
    transform: translateY(0);
  }
  50% {
    transform: translateY(-10px);
  }
}

@keyframes glow {
  from {
    text-shadow: 0 0 5px rgba(147, 51, 234, 0.5), 0 0 10px rgba(147, 51, 234, 0.5);
  }
  to {
    text-shadow: 0 0 10px rgba(147, 51, 234, 0.8), 0 0 20px rgba(147, 51, 234, 0.8), 0 0 30px rgba(147, 51, 234, 0.6);
  }
}

@keyframes fade-in {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes grid-move {
  0% {
    background-position: 0 0;
  }
  100% {
    background-position: 100px 100px;
  }
}

@keyframes gradient-animation {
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

/* 滚动条样式 */
::-webkit-scrollbar {
  width: 8px;
}

::-webkit-scrollbar-track {
  background: #0f172a;
}

::-webkit-scrollbar-thumb {
  background: rgba(147, 51, 234, 0.6);
  border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
  background: rgba(147, 51, 234, 0.8);
}

/* 移动端优化 */
@media (max-width: 640px) {
  .text-shadow {
    text-shadow: 0 1px 2px rgba(0, 0, 0, 0.5), 0 0 5px rgba(147, 51, 234, 0.3);
  }
  
  .btn-primary,
  .btn-secondary {
    padding: 0.75rem 1.5rem;
    font-size: 0.875rem;
  }
}
</style>

<style scoped>
/* 响应式调整 */
@media (max-width: 768px) {
  /* 调整主内容区域内边距 */
  main {
    padding-top: 20px;
  }
  
  /* 调整section内边距 */
  section {
    padding-left: 12px !important;
    padding-right: 12px !important;
  }
  
  /* 调整标题大小 */
  h1 {
    font-size: 2.5rem !important;
  }
  
  h2 {
    font-size: 2rem !important;
  }
  
  /* 调整按钮样式 */
  .btn-primary,
  .btn-secondary {
    padding: 0.75rem 1.5rem !important;
    font-size: 0.9rem !important;
  }
}

/* 针对小屏移动设备的调整 */
@media (max-width: 480px) {
  /* 进一步调整标题大小 */
  h1 {
    font-size: 2rem !important;
  }
  
  h2 {
    font-size: 1.75rem !important;
  }
  
  /* 调整段落文字大小 */
  p {
    font-size: 0.95rem !important;
  }
  
  /* 调整按钮容器为垂直排列 */
  .flex.sm\:flex-row {
    flex-direction: column !important;
    align-items: center !important;
  }
  
  /* 调整倒计时组件网格布局为单列 */
  .grid.grid-cols-1.md\:grid-cols-2 {
    grid-template-columns: 1fr !important;
  }
}

/* 针对超大屏幕的优化 */
@media (min-width: 1280px) {
  .container {
    max-width: 1200px;
  }
}
</style>
