<template>
  <div class="dates-page">
    <section id="important-dates" class="py-20 relative overflow-hidden" style="isolation: isolate;">
      <div class="absolute inset-0 z-0">
        <div class="absolute inset-0 bg-gradient-to-b from-[#0f172a]/80 to-[#1e1b4b]/90"></div>
      </div>
      
      <div class="container mx-auto px-4 z-10">
        <!-- 标题区域 -->
        <div class="text-center mb-16">
          <div class="inline-block mb-6">
            <h2 class="text-[clamp(2rem,5vw,3.5rem)] font-bold text-white mb-4">重要日期</h2>
            <div class="h-1 w-32 bg-gradient-to-r from-[#ff007f] to-[#00f0ff] mx-auto"></div>
          </div>
          <p class="text-[clamp(1rem,2vw,1.25rem)] text-[#e2e8f0] max-w-2xl mx-auto">
            记录我们爱情旅程中的每一个重要里程碑，这些特殊的日子见证了我们的成长
          </p>
        </div>
        
        <!-- 日期列表 -->
        <div class="relative max-w-3xl mx-auto">
          <!-- 时间线 -->
          <div class="absolute left-0 md:left-1/2 transform md:-translate-x-1/2 top-0 bottom-0 w-1 bg-gradient-to-b from-[#ff007f] to-[#00f0ff]"></div>
          
          <!-- 日期项 -->
          <div 
            v-for="(date, index) in importantDates" 
            :key="date.id"
            :class="['relative mb-16', index % 2 === 0 ? 'md:pr-1/2 md:text-right' : 'md:pl-1/2']"
          >
            <!-- 日期圆圈 -->
            <div 
              class="absolute top-0 left-0 md:left-1/2 transform md:-translate-x-1/2 -translate-y-1/2 w-10 h-10 rounded-full bg-gradient-to-r from-[#ff007f] to-[#00f0ff] flex items-center justify-center shadow-lg shadow-[#ff007f]/30 z-10"
            >
              <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
            
            <!-- 日期内容 -->
            <div 
              class="ml-12 md:ml-0 bg-white/5 backdrop-blur-sm p-6 rounded-lg border border-white/10 transition-all duration-300 hover:bg-white/10 hover:shadow-xl"
              :class="index % 2 === 0 ? 'md:mr-8' : 'md:ml-8'"
            >
              <div class="date-badge inline-block px-4 py-1 rounded-full bg-[#ff007f]/20 text-[#ff007f] text-sm font-medium mb-3">
                {{ formatDate(date.date) }}
              </div>
              <h3 class="text-2xl font-bold text-white mb-2">{{ date.title }}</h3>
              <p class="text-[#e2e8f0] mb-4">{{ date.description }}</p>
              <div v-if="date.image" class="rounded-lg overflow-hidden">
                <img 
                  :src="date.image" 
                  :alt="date.title" 
                  class="w-full h-48 object-cover transition-transform duration-300 hover:scale-105"
                />
              </div>
              <div class="mt-4 text-[#e2e8f0]/70 text-sm">
                {{ getDaysSince(date.date) }}
              </div>
            </div>
          </div>
        </div>
        
        <!-- 添加新日期按钮 -->
        <div class="text-center mt-16">
          <button class="btn-secondary px-8 py-3 rounded-full hover:scale-105 transition-transform">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 mr-2 inline" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
            </svg>
            添加新的重要日期
          </button>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">


// 重要日期数据接口
interface ImportantDate {
  id: number
  title: string
  description: string
  date: string
  image?: string
}

// 重要日期数据
const importantDates: ImportantDate[] = [
  {
    id: 1,
    title: '初次相遇',
    description: '在那家温馨的咖啡馆，我们偶然相遇，命运的齿轮开始转动。',
    date: '2022-12-25',
    image: '@/assets/date-1.jpg'
  },
  {
    id: 2,
    title: '第一次约会',
    description: '我们正式开始了第一次约会，看了一场浪漫的电影，聊了很多很多。',
    date: '2023-02-14',
    image: '@/assets/date-2.jpg'
  },
  {
    id: 3,
    title: '确认关系',
    description: '在那个美丽的夜晚，我们正式确定了恋爱关系，开始了美好的旅程。',
    date: '2023-03-15',
    image: '@/assets/date-3.jpg'
  },
  {
    id: 4,
    title: '第一次旅行',
    description: '我们一起去了海边，度过了难忘的假期，留下了许多美好的回忆。',
    date: '2023-05-01',
    image: '@/assets/date-4.jpg'
  },
  {
    id: 5,
    title: '一周年纪念',
    description: '不知不觉已经在一起一年了，我们的感情越来越深厚。',
    date: '2023-12-25',
    image: '@/assets/date-5.jpg'
  },
  {
    id: 6,
    title: '订婚仪式',
    description: '在亲朋好友的见证下，我们正式订婚，约定了美好的未来。',
    date: '2024-05-20',
    image: '@/assets/date-6.jpg'
  }
]

// 格式化日期
const formatDate = (dateString: string) => {
  const date = new Date(dateString)
  const year = date.getFullYear()
  const month = String(date.getMonth() + 1).padStart(2, '0')
  const day = String(date.getDate()).padStart(2, '0')
  return `${year}.${month}.${day}`
}

// 计算距离现在的天数
const getDaysSince = (dateString: string) => {
  const date = new Date(dateString)
  const now = new Date()
  const diffTime = Math.abs(now.getTime() - date.getTime())
  const diffDays = Math.floor(diffTime / (1000 * 60 * 60 * 24))
  
  const dateObj = new Date(dateString)
  const isFuture = dateObj > now
  
  if (isFuture) {
    return `还有 ${diffDays} 天到来`
  } else {
    return `${diffDays} 天前的今天`
  }
}
</script>

<style scoped>
/* 页面基础样式 */
.dates-page {
  background-color: #0f172a;
}

/* 日期内容卡片样式 */
.ml-12 {
  margin-left: 3rem !important;
}

.bg-white\/5 {
  background-color: rgba(255, 255, 255, 0.05) !important;
  backdrop-filter: blur(10px) !important;
  border-radius: 0.75rem !important;
  border: 1px solid rgba(255, 255, 255, 0.1) !important;
  transition: all 0.3s ease !important;
}

.bg-white\/5:hover {
  background-color: rgba(255, 255, 255, 0.1) !important;
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.3), 0 10px 10px -5px rgba(0, 0, 0, 0.2) !important;
  border-color: rgba(255, 0, 127, 0.5) !important;
}

/* 日期徽章样式 */
.date-badge {
  background-color: rgba(255, 0, 127, 0.2) !important;
  color: #ff007f !important;
  padding: 0.25rem 1rem !important;
  border-radius: 9999px !important;
  font-size: 0.875rem !important;
  font-weight: 500 !important;
  margin-bottom: 0.75rem !important;
  display: inline-block !important;
}

/* 标题样式 */
.text-2xl {
  font-size: 1.5rem !important;
  font-weight: 700 !important;
  color: white !important;
  margin-bottom: 0.5rem !important;
}

/* 描述文字样式 */
.text-\[\#e2e8f0\] {
  color: #e2e8f0 !important;
  line-height: 1.6 !important;
  margin-bottom: 1rem !important;
}

/* 图片样式 */
img {
  width: 100% !important;
  height: 192px !important;
  object-fit: cover !important;
  border-radius: 0.5rem !important;
  transition: transform 0.3s ease !important;
}

img:hover {
  transform: scale(1.05) !important;
}

/* 时间线样式 */
.w-1 {
  width: 4px !important;
  background: linear-gradient(to bottom, #ff007f, #00f0ff) !important;
}

/* 日期圆圈样式 */
.w-10 {
  width: 40px !important;
  height: 40px !important;
  border-radius: 50% !important;
  background: linear-gradient(to right, #ff007f, #00f0ff) !important;
  box-shadow: 0 0 20px rgba(255, 0, 127, 0.3) !important;
  z-index: 10 !important;
}

/* 响应式样式 */
@media (max-width: 768px) {
  .ml-12 {
    margin-left: 3rem !important;
  }
  
  .md\:pr-1\/2,
  .md\:pl-1\/2,
  .md\:mr-8,
  .md\:ml-8 {
    padding-right: 0 !important;
    padding-left: 0 !important;
    margin-right: 0 !important;
    margin-left: 0 !important;
    text-align: left !important;
  }
  
  .md\:left-1\/2 {
    left: 12px !important;
  }
  
  .bg-white\/5 {
    padding: 1rem !important;
  }
  
  .text-2xl {
    font-size: 1.25rem !important;
  }
  
  img {
    height: 150px !important;
  }
}

@media (max-width: 640px) {
  h2 {
    font-size: 2rem !important;
  }
  
  .text-center.mb-16 {
    margin-bottom: 2rem !important;
  }
  
  .mb-16 {
    margin-bottom: 3rem !important;
  }
}
</style>