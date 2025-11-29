<script setup lang="ts">
// 平滑滚动到指定区域
const scrollToSection = (sectionId: string) => {
  try {
    const element = document.getElementById(sectionId)
    if (element) {
      element.scrollIntoView({ behavior: 'smooth' })
    } else {
      console.warn(`Element with ID '${sectionId}' not found`)
    }
  } catch (error) {
    console.error('Error scrolling to section:', error)
  }
}

// 社交媒体链接数据
const socialLinks = [
  { name: 'Instagram', icon: 'fab fa-instagram', url: '#' },
  { name: 'Facebook', icon: 'fab fa-facebook', url: '#' },
  { name: 'Twitter', icon: 'fab fa-twitter', url: '#' },
  { name: 'WeChat', icon: 'fab fa-weixin', url: '#' }
]

// 快速导航数据
const quickLinks = [
  { name: '首页', id: 'home' },
  { name: '我们的故事', id: 'story' },
  { name: '甜蜜瞬间', id: 'moments' },
  { name: '重要日期', id: 'countdown' },
  { name: '记忆画廊', id: 'gallery' }
]
</script>

<template>
  <footer class="bg-dark/80 backdrop-blur-md border-t border-primary/30 py-12">
    <div class="container mx-auto px-4">
      <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
        <!-- 网站信息 -->
        <div class="col-span-1">
          <div class="flex items-center space-x-2 mb-4">
            <div class="w-10 h-10 rounded-full bg-primary flex items-center justify-center">
              <i class="fas fa-heart text-white text-xl"></i>
            </div>
            <span class="font-orbitron font-bold text-2xl text-white text-shadow">星际之恋</span>
          </div>
          <p class="text-white/70 mb-4">
            记录我们在浩瀚星空中相遇、相知、相爱的美好旅程。每一颗星都见证着我们的故事，每一段记忆都珍藏在星云中。
          </p>
          <div class="flex space-x-4">
            <a 
              v-for="(link, index) in socialLinks" 
              :key="index"
              :href="link.url" 
              :aria-label="link.name"
              class="w-10 h-10 rounded-full bg-primary/20 flex items-center justify-center text-white hover:bg-primary transition-colors duration-300"
            >
              <i :class="link.icon"></i>
            </a>
          </div>
        </div>
        
        <!-- 快速导航 -->
        <div class="col-span-1">
          <h3 class="font-orbitron font-bold text-xl text-white mb-4">快速导航</h3>
          <ul class="space-y-2">
            <li 
              v-for="(link, index) in quickLinks" 
              :key="index"
            >
              <a 
                href="#" 
                :class="link.id"
                class="text-white/70 hover:text-primary transition-colors duration-300"
                @click.prevent="scrollToSection(link.id)"
              >
                {{ link.name }}
              </a>
            </li>
          </ul>
        </div>
        
        <!-- 爱情誓言 -->
        <div class="col-span-1">
          <h3 class="font-orbitron font-bold text-xl text-white mb-4">爱情誓言</h3>
          <div class="bg-primary/10 p-6 rounded-lg border border-primary/30">
            <p class="text-white/80 italic">
              "在浩瀚的宇宙中，我们相遇；在繁星的见证下，我们相爱。无论是潮起潮落，还是斗转星移，我对你的爱将永不变。"
            </p>
            <p class="text-white/60 text-right mt-3">
              — 永远爱你的我们
            </p>
          </div>
        </div>
      </div>
      
      <!-- 版权信息 -->
      <div class="border-t border-white/10 mt-12 pt-6 text-center">
        <p class="text-white/60 text-sm">
          &copy; {{ new Date().getFullYear() }} 星际之恋 | 以爱为名，星辰为证
        </p>
      </div>
    </div>
  </footer>
</template>

<style scoped>
/* 样式已通过Tailwind类实现 */
</style>