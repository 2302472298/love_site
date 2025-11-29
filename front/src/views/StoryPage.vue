<template>
  <div class="story-page">
    <section class="min-h-screen py-20 relative">
      <div class="container mx-auto px-4">
        <!-- 标题区域 -->
        <div class="text-center mb-16">
          <h2 class="text-4xl md:text-5xl font-bold mb-6 text-[#ff007f]">我们的故事</h2>
          <p class="text-lg text-gray-600 max-w-2xl mx-auto">
            从初次相遇到如今的陪伴，记录我们爱情旅程中的每一个美好瞬间
          </p>
        </div>
        
        <!-- 故事内容区域 -->
        <div class="max-w-4xl mx-auto">
          <div 
            v-for="story in stories" 
            :key="story.id"
            class="story-card mb-12 bg-white rounded-xl shadow-lg overflow-hidden transition-all duration-300 hover:shadow-xl"
          >
            <!-- 左侧图片块 -->
            <div class="md:flex">
              <div v-if="story.image" class="md:w-1/3 h-64 md:h-auto">
                <img 
                  :src="story.image" 
                  :alt="story.title" 
                  class="w-full h-full object-cover transition-transform duration-500 hover:scale-105"
                />
              </div>
              
              <!-- 右侧内容块 -->
              <div class="p-6 md:p-8 md:w-2/3">
                <div class="story-date text-[#ff007f] font-semibold mb-3">{{ story.date }}</div>
                <h3 class="story-title text-2xl font-bold mb-4 text-gray-800">{{ story.title }}</h3>
                <p class="story-content text-gray-600 leading-relaxed">
                  {{ story.content }}
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
// 故事数据接口定义
interface Story {
  id: number
  date: string
  title: string
  content: string
  image?: string
}

// 故事数据
const stories: Story[] = [
  {
    id: 1,
    date: '2022.12.25',
    title: '初次相遇',
    content: '在那个冬日的午后，我们在咖啡店偶然相遇。你那温暖的笑容和明亮的眼睛，让我一下子就记住了你。那天，我们聊了很久很久，仿佛有说不完的话题。',
    image: 'https://via.placeholder.com/600x400?text=Story+1'
  },
  {
    id: 2,
    date: '2023.02.14',
    title: '第一次约会',
    content: '情人节这天，我鼓起勇气约你看电影。那部浪漫的爱情片，似乎也在为我们的故事增添着甜蜜的氛围。散场后，我们漫步在灯光璀璨的街道上，许下了许多美好的约定。',
    image: 'https://via.placeholder.com/600x400?text=Story+2'
  },
  {
    id: 3,
    date: '2023.05.01',
    title: '第一次旅行',
    content: '五一假期，我们一起去了海边。蔚蓝的大海，金色的沙滩，和你在身边的每一刻，都让我感到无比幸福。我们在海边留下了足迹，也在彼此的心中留下了深刻的印记。',
    image: 'https://via.placeholder.com/600x400?text=Story+3'
  },
  {
    id: 4,
    date: '2023.12.25',
    title: '一周年纪念',
    content: '一年的时光转瞬即逝，我们的感情却越来越深厚。在我们相遇的咖啡店，我向你许下了承诺，希望能和你一起走过未来的每一个春夏秋冬。',
    image: 'https://via.placeholder.com/600x400?text=Story+4'
  },
  {
    id: 5,
    date: '2024.05.20',
    title: '订婚时刻',
    content: '在这个充满爱的日子里，我正式向你求婚。当你点头的那一刻，我知道，我找到了生命中最重要的人。我们的故事，才刚刚开始。',
    image: 'https://via.placeholder.com/600x400?text=Story+5'
  }
]
</script>

<style scoped>
/* 故事卡片样式 */
.story-card {
  background-color: #ffffff;
  border-radius: 1rem;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
}

.story-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.12);
}

/* 故事日期样式 */
.story-date {
  color: #ff007f;
  font-weight: 600;
  margin-bottom: 0.75rem;
  font-size: 1.1rem;
}

/* 故事标题样式 */
.story-title {
  color: #1e293b;
  font-size: 1.75rem;
  font-weight: 700;
  margin-bottom: 1rem;
}

/* 故事内容样式 */
.story-content {
  color: #475569;
  line-height: 1.7;
  font-size: 1rem;
}

/* 故事图片样式 */
img {
  transition: transform 0.5s ease;
}

img:hover {
  transform: scale(1.05);
}

/* 响应式样式 */
@media (max-width: 768px) {
  .story-card {
    margin-bottom: 2rem;
  }
  
  .story-title {
    font-size: 1.5rem;
  }
  
  .p-6, .p-8 {
    padding: 1.5rem !important;
  }
  
  h2 {
    font-size: 2.5rem;
  }
}

@media (max-width: 640px) {
  .story-title {
    font-size: 1.35rem;
  }
  
  .p-6, .p-8 {
    padding: 1.25rem !important;
  }
  
  h2 {
    font-size: 2.2rem;
  }
  
  .text-lg {
    font-size: 1rem;
  }
}
</style>