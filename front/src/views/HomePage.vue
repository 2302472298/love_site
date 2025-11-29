<template>
  <div class="home-page">
    <!-- Hero区域 -->
    <section id="home" class="min-h-screen flex items-center justify-center relative overflow-hidden">
      <div class="absolute inset-0 z-0">
        <div class="absolute inset-0 bg-gradient-to-b from-[#0f172a]/70 to-[#1e1b4b]/80"></div>
        <div class="absolute inset-0 bg-[url('@/assets/grid-bg.png')] bg-repeat opacity-10 animate-grid-move"></div>
      </div>
      
      <div class="container mx-auto px-4 z-10">
        <div class="text-center max-w-4xl mx-auto">
          <h1 class="text-[clamp(2.5rem,8vw,5rem)] font-bold text-white mb-6 leading-tight text-shadow animate-glow">
            {{ title }}
          </h1>
          
          <p class="text-[clamp(1.1rem,3vw,1.5rem)] text-[#e2e8f0] mb-10 max-w-3xl mx-auto text-shadow">
            {{ subtitle }}
          </p>
          
          <div class="flex flex-col sm:flex-row justify-center gap-4 mb-12">
            <router-link to="/story" class="btn-primary">
              探索我们的故事
            </router-link>
            <router-link to="/gallery" class="btn-secondary">
              浏览记忆画廊
            </router-link>
          </div>
          
          <!-- 倒计时组件 -->
          <div v-if="showCountdown" class="countdown-container">
            <h3 class="text-xl text-white mb-4">距离 {{ countdownTitle }} 还有:</h3>
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 max-w-3xl mx-auto">
              <div class="countdown-item bg-white/10 backdrop-blur-sm rounded-lg p-4 border border-white/20">
                <div class="text-3xl font-bold text-white">{{ days }}</div>
                <div class="text-sm text-white/70">天</div>
              </div>
              <div class="countdown-item bg-white/10 backdrop-blur-sm rounded-lg p-4 border border-white/20">
                <div class="text-3xl font-bold text-white">{{ hours }}</div>
                <div class="text-sm text-white/70">时</div>
              </div>
              <div class="countdown-item bg-white/10 backdrop-blur-sm rounded-lg p-4 border border-white/20">
                <div class="text-3xl font-bold text-white">{{ minutes }}</div>
                <div class="text-sm text-white/70">分</div>
              </div>
              <div class="countdown-item bg-white/10 backdrop-blur-sm rounded-lg p-4 border border-white/20">
                <div class="text-3xl font-bold text-white">{{ seconds }}</div>
                <div class="text-sm text-white/70">秒</div>
              </div>
            </div>
          </div>
          
          <!-- 故事预览区域 -->
        <div class="mt-20 animate-fade-in-up animation-delay-700">
          <div class="bg-white/10 backdrop-blur-md p-8 rounded-2xl border border-white/20 shadow-xl max-w-4xl mx-auto">
              <h3 class="text-2xl font-semibold text-white mb-8">最近的故事</h3>
              
              <div class="space-y-6">
                <div v-for="story in featuredStories" :key="story.id" class="bg-white/5 p-6 rounded-xl backdrop-blur-sm transition-all duration-300 hover:bg-white/10">
                  <div class="flex flex-col md:flex-row gap-6 items-center">
                    <div v-if="story.image" class="md:w-1/3 w-full h-48 md:h-auto">
                      <img 
                        :src="story.image" 
                        :alt="story.title" 
                        class="w-full h-full object-cover rounded-lg transition-transform duration-500 hover:scale-105"
                      />
                    </div>
                    
                    <div class="md:w-2/3 w-full text-left">
                      <div class="text-[#ff007f] font-semibold mb-2">{{ story.date }}</div>
                      <h4 class="text-xl font-bold text-white mb-3">{{ story.title }}</h4>
                      <p class="text-gray-300 mb-4 line-clamp-3">{{ getStorySummary(story.content) }}</p>
                      <router-link to="/story" class="inline-flex items-center text-[#00f0ff] hover:text-[#66f0ff] transition-colors">
                        查看更多
                        <svg class="ml-2 w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 5l7 7m0 0l-7 7m7-7H3"></path>
                        </svg>
                      </router-link>
                    </div>
                  </div>
                </div>
              </div>
              
              <div class="mt-8 text-center">
                <router-link to="/story" class="btn btn-outline px-8 py-2 rounded-full border border-white/30 hover:bg-white/10 text-white font-semibold transition-all duration-300 transform hover:scale-105">
                  查看所有故事
                </router-link>
              </div>
            </div>
          </div>
        </div>
      </div>
      
      <div class="absolute bottom-10 left-0 right-0 flex justify-center animate-bounce">
        <router-link to="/story" class="text-white/80 hover:text-white transition-colors">
          <svg xmlns="http://www.w3.org/2000/svg" class="h-10 w-10" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 14l-7 7m0 0l-7-7m7 7V3" />
          </svg>
        </router-link>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted, computed } from 'vue'




// 页面标题和副标题
const title = ref('我们的爱情故事')
const subtitle = ref('从相识、相知到相爱，记录我们生命中每一个美好的瞬间')

// 倒计时配置
const showCountdown = ref(true)
const countdownTitle = ref('我们的周年纪念日')
const targetDate = ref('2025-12-25') // 可以根据实际情况修改

// 倒计时计算
const days = ref(0)
const hours = ref(0)
const minutes = ref(0)
const seconds = ref(0)

let countdownInterval: number | null = null

// 故事数据接口定义
interface Story {
  id: number
  date: string
  title: string
  content: string
  image?: string
}

// 故事数据 - 只显示最近的2个故事
const stories: Story[] = [
  {
    id: 5,
    date: '2024.05.20',
    title: '订婚时刻',
    content: '在这个充满爱的日子里，我正式向你求婚。当你点头的那一刻，我知道，我找到了生命中最重要的人。我们的故事，才刚刚开始。',
    image: 'https://via.placeholder.com/600x400?text=Story+5'
  },
  {
    id: 4,
    date: '2023.12.25',
    title: '一周年纪念',
    content: '一年的时光转瞬即逝，我们的感情却越来越深厚。在我们相遇的咖啡店，我向你许下了承诺，希望能和你一起走过未来的每一个春夏秋冬。',
    image: 'https://via.placeholder.com/600x400?text=Story+4'
  }
]

// 计算精选故事（限制显示数量）
const featuredStories = computed(() => stories.slice(0, 2))

// 获取故事摘要（限制长度）
const getStorySummary = (content: string, maxLength: number = 120): string => {
  if (content.length <= maxLength) {
    return content
  }
  return content.substring(0, maxLength) + '...'
}

const calculateTimeLeft = () => {
  const difference = new Date(targetDate.value).getTime() - new Date().getTime()
  
  if (difference > 0) {
    days.value = Math.floor(difference / (1000 * 60 * 60 * 24))
    hours.value = Math.floor((difference % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60))
    minutes.value = Math.floor((difference % (1000 * 60 * 60)) / (1000 * 60))
    seconds.value = Math.floor((difference % (1000 * 60)) / 1000)
  }
}

onMounted(() => {
  calculateTimeLeft()
  countdownInterval = window.setInterval(calculateTimeLeft, 1000)
})

onUnmounted(() => {
  if (countdownInterval) {
    clearInterval(countdownInterval)
  }
})
</script>

<style scoped>
/* 倒计时容器样式 */
.countdown-container {
  margin-top: 2rem;
  padding: 1.5rem;
  background-color: rgba(0, 0, 0, 0.3);
  backdrop-filter: blur(10px);
  border-radius: 1rem;
  border: 1px solid rgba(255, 255, 255, 0.1);
}

/* 倒计时项样式 */
.countdown-item {
  transition: all 0.3s ease;
}

.countdown-item:hover {
  transform: scale(1.05);
  background-color: rgba(255, 255, 255, 0.15);
}

/* 故事预览样式 */
.line-clamp-3 {
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.space-y-6 {
  gap: 1.5rem;
}

/* 动画效果 */
.animate-bounce {
  animation: bounce 2s infinite;
}

@keyframes bounce {
  0%, 20%, 50%, 80%, 100% {
    transform: translateY(0);
  }
  40% {
    transform: translateY(-20px);
  }
  60% {
    transform: translateY(-10px);
  }
}

/* 响应式调整 */
@media (max-width: 768px) {
  .space-y-6 {
    gap: 1.5rem;
  }
  
  .p-6 {
    padding: 1.5rem;
  }
  
  .p-8 {
    padding: 2rem;
  }
}

@media (max-width: 640px) {
  .countdown-container {
    padding: 1rem;
  }
  
  h1 {
    font-size: 2.5rem !important;
  }
  
  .flex.sm\:flex-row {
    flex-direction: column !important;
    align-items: center !important;
  }
  
  .space-y-6 {
    gap: 1.25rem;
  }
  
  .p-6 {
    padding: 1.25rem;
  }
  
  .p-8 {
    padding: 1.75rem;
  }
  
  .h-48 {
    height: 180px;
  }
}
</style>