<template>
  <div class="moments-page">
    <section id="moments" class="py-20 relative overflow-hidden" style="isolation: isolate;">
      <div class="absolute inset-0 z-0">
        <div class="absolute inset-0 bg-gradient-to-b from-[#0f172a]/80 to-[#1e1b4b]/90"></div>
      </div>
      
      <div class="container mx-auto px-4 z-10">
        <!-- 标题区域 -->
        <div class="text-center mb-16">
          <div class="inline-block mb-6">
            <h2 class="text-[clamp(2rem,5vw,3.5rem)] font-bold text-white mb-4">甜蜜瞬间</h2>
            <div class="h-1 w-32 bg-gradient-to-r from-[#ff007f] to-[#00f0ff] mx-auto"></div>
          </div>
          <p class="text-[clamp(1rem,2vw,1.25rem)] text-[#e2e8f0] max-w-2xl mx-auto">
            记录我们生活中每一个温馨、浪漫的时刻，这些美好的回忆将永远珍藏在我们心中
          </p>
        </div>
        
        <!-- 过滤器 -->
        <div class="flex flex-wrap justify-center gap-4 mb-12">
          <button 
            v-for="category in categories" 
            :key="category"
            :class="['px-5 py-2 rounded-full transition-all duration-300', 
                     selectedCategory === category ? 
                     'bg-gradient-to-r from-[#ff007f] to-[#00f0ff] text-white font-medium' : 
                     'bg-white/10 text-white hover:bg-white/20']"
            @click="selectedCategory = category"
          >
            {{ category }}
          </button>
        </div>
        
        <!-- 瞬间卡片网格 -->
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
          <div 
            v-for="moment in filteredMoments" 
            :key="moment.id"
            class="moment-card bg-white/5 backdrop-blur-sm rounded-lg overflow-hidden group transition-all duration-300 hover:-translate-y-2 hover:shadow-xl"
          >
            <div class="relative overflow-hidden">
              <img 
                :src="moment.image" 
                :alt="moment.title" 
                class="w-full h-64 object-cover transition-transform duration-500 group-hover:scale-110"
              />
              <div class="absolute inset-0 bg-gradient-to-t from-black/70 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex items-end">
                <div class="p-4 w-full">
                  <div class="flex justify-between items-center">
                    <span class="text-white text-sm">{{ moment.date }}</span>
                    <button class="text-white hover:text-[#ff007f] transition-colors">
                      <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
                      </svg>
                    </button>
                  </div>
                </div>
              </div>
            </div>
            <div class="p-5">
              <h3 class="text-xl font-semibold text-white mb-2">{{ moment.title }}</h3>
              <p class="text-[#e2e8f0] mb-4 line-clamp-2">{{ moment.description }}</p>
              <div class="flex justify-between items-center">
                <span class="text-sm text-[#e2e8f0]/70">{{ moment.location }}</span>
                <span class="text-xs px-2 py-1 bg-[#ff007f]/20 text-[#ff007f] rounded-full">{{ moment.category }}</span>
              </div>
            </div>
          </div>
        </div>
        
        <!-- 加载更多按钮 -->
        <div class="text-center mt-12">
          <button class="btn-primary px-8 py-3 rounded-full hover:scale-105 transition-transform">
            加载更多回忆
          </button>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'

// 甜蜜瞬间数据接口
interface Moment {
  id: number
  title: string
  description: string
  image: string
  date: string
  location: string
  category: string
}

// 分类数据
const categories = ['全部', '约会', '旅行', '生日', '节日', '日常']
const selectedCategory = ref('全部')

// 甜蜜瞬间数据
const moments: Moment[] = [
  {
    id: 1,
    title: '第一次约会',
    description: '在那家我们常去的咖啡馆，度过了美好的下午时光，聊了很多很多话题。',
    image: 'https://via.placeholder.com/400x300?text=Coffee+Date',
    date: '2022.12.25',
    location: '街角咖啡馆',
    category: '约会'
  },
  {
    id: 2,
    title: '海边度假',
    description: '蓝天、白云、碧海，和你一起在沙滩上留下了我们的足迹。',
    image: 'https://via.placeholder.com/400x300?text=Beach+Trip',
    date: '2023.05.01',
    location: '三亚海滩',
    category: '旅行'
  },
  {
    id: 3,
    title: '生日惊喜',
    description: '为你准备了一个特别的生日派对，看到你开心的笑容，一切都值得了。',
    image: 'https://via.placeholder.com/400x300?text=Movie+Night',
    date: '2023.06.15',
    location: '家里',
    category: '生日'
  },
  {
    id: 4,
    title: '情人节晚餐',
    description: '精心准备的烛光晚餐，浪漫的氛围，让我们的感情更加深厚。',
    image: 'https://via.placeholder.com/400x300?text=Anniversary',
    date: '2023.02.14',
    location: '法式餐厅',
    category: '节日'
  },
  {
    id: 5,
    title: '一起做饭',
    description: '周末的早晨，我们一起在厨房做早餐，简单却温馨的时光。',
    image: 'https://via.placeholder.com/400x300?text=Picnic',
    date: '2023.09.10',
    location: '家里',
    category: '日常'
  },
  {
    id: 6,
    title: '游乐园之旅',
    description: '像孩子一样在游乐园玩耍，过山车、旋转木马，留下了许多欢乐的回忆。',
    image: 'https://via.placeholder.com/400x300?text=Travel',
    date: '2023.10.01',
    location: '欢乐谷',
    category: '约会'
  },
  {
    id: 7,
    title: '雪山旅行',
    description: '第一次一起看雪，纯白的世界里，我们的手紧紧相握。',
    image: '@/assets/moment-7.jpg',
    date: '2023.12.30',
    location: '长白山',
    category: '旅行'
  },
  {
    id: 8,
    title: '新年倒数',
    description: '在城市的最高点，一起迎接新年的到来，许下美好的愿望。',
    image: '@/assets/moment-8.jpg',
    date: '2023.12.31',
    location: '城市观景台',
    category: '节日'
  },
  {
    id: 9,
    title: '纪念日晚餐',
    description: '一周年纪念日，回到我们第一次相遇的地方，感慨时光流逝。',
    image: '@/assets/moment-9.jpg',
    date: '2023.12.25',
    location: '街角咖啡馆',
    category: '约会'
  }
]

// 过滤后的瞬间数据
const filteredMoments = computed(() => {
  if (selectedCategory.value === '全部') {
    return moments
  }
  return moments.filter(moment => moment.category === selectedCategory.value)
})
</script>

<style scoped>
/* 页面基础样式 */
.moments-page {
  background-color: #0f172a;
}

/* 瞬间卡片样式 */
.moment-card {
  background-color: rgba(255, 255, 255, 0.05) !important;
  backdrop-filter: blur(10px) !important;
  border-radius: 0.75rem !important;
  overflow: hidden !important;
  transition: all 0.3s ease !important;
  border: 1px solid rgba(255, 255, 255, 0.1) !important;
}

.moment-card:hover {
  transform: translateY(-8px) !important;
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.3), 0 10px 10px -5px rgba(0, 0, 0, 0.2) !important;
  border-color: rgba(255, 0, 127, 0.5) !important;
}

/* 图片容器样式 */
.moment-card .relative {
  overflow: hidden !important;
}

.moment-card img {
  width: 100% !important;
  height: 256px !important;
  object-fit: cover !important;
  transition: transform 0.5s ease !important;
}

.moment-card:hover img {
  transform: scale(1.1) !important;
}

/* 卡片内容样式 */
.moment-card .p-5 {
  padding: 1.25rem !important;
}

.moment-card h3 {
  color: white !important;
  font-size: 1.25rem !important;
  font-weight: 600 !important;
  margin-bottom: 0.5rem !important;
}

.moment-card p {
  color: #e2e8f0 !important;
  font-size: 0.95rem !important;
  line-height: 1.6 !important;
  margin-bottom: 1rem !important;
  display: -webkit-box !important;
  -webkit-line-clamp: 2 !important;
  -webkit-box-orient: vertical !important;
  overflow: hidden !important;
}

/* 分类标签样式 */
.moment-card .text-xs {
  font-size: 0.75rem !important;
  padding: 0.25rem 0.75rem !important;
  background-color: rgba(255, 0, 127, 0.2) !important;
  color: #ff007f !important;
  border-radius: 9999px !important;
}

/* 渐变覆盖层动画 */
.moment-card .bg-gradient-to-t {
  opacity: 0 !important;
  transition: opacity 0.3s ease !important;
}

.moment-card:hover .bg-gradient-to-t {
  opacity: 1 !important;
}

/* 响应式样式 */
@media (max-width: 1024px) {
  .grid.grid-cols-1.sm\:grid-cols-2.lg\:grid-cols-3 {
    grid-template-columns: repeat(2, 1fr) !important;
  }
  
  .moment-card img {
    height: 200px !important;
  }
}

@media (max-width: 640px) {
  .grid.grid-cols-1.sm\:grid-cols-2.lg\:grid-cols-3 {
    grid-template-columns: 1fr !important;
  }
  
  .flex.flex-wrap {
    gap: 0.5rem !important;
  }
  
  .flex.flex-wrap button {
    padding: 0.5rem 1rem !important;
    font-size: 0.875rem !important;
  }
  
  .moment-card img {
    height: 250px !important;
  }
  
  h2 {
    font-size: 2rem !important;
  }
}
</style>