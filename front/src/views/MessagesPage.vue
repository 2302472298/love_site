<template>
  <div class="messages-page">
    <section id="love-messages" class="py-20 relative overflow-hidden" style="isolation: isolate;">
      <div class="absolute inset-0 z-0">
        <div class="absolute inset-0 bg-gradient-to-b from-[#0f172a]/80 to-[#1e1b4b]/90"></div>
      </div>
      
      <div class="container mx-auto px-4 z-10">
        <!-- 标题区域 -->
        <div class="text-center mb-16">
          <div class="inline-block mb-6">
            <h2 class="text-[clamp(2rem,5vw,3.5rem)] font-bold text-white mb-4">爱的留言板</h2>
            <div class="h-1 w-32 bg-gradient-to-r from-[#ff007f] to-[#00f0ff] mx-auto"></div>
          </div>
          <p class="text-[clamp(1rem,2vw,1.25rem)] text-[#e2e8f0] max-w-2xl mx-auto">
            在这里写下你想对我说的话，每一条留言都是我们爱情的见证
          </p>
        </div>
        
        <!-- 留言表单 -->
        <div class="max-w-2xl mx-auto mb-16">
          <div class="bg-white/5 backdrop-blur-sm rounded-xl p-6 border border-white/10">
            <h3 class="text-xl font-bold text-white mb-4">写下你的留言</h3>
            <div class="space-y-4">
              <div>
                <label for="message-title" class="block text-sm font-medium text-[#e2e8f0] mb-1">标题</label>
                <input 
                  id="message-title"
                  v-model="newMessage.title"
                  type="text"
                  class="w-full bg-white/10 border border-white/20 rounded-lg px-4 py-3 text-white placeholder-white/40 focus:outline-none focus:ring-2 focus:ring-[#ff007f]"
                  placeholder="给你的留言起个标题..."
                />
              </div>
              <div>
                <label for="message-content" class="block text-sm font-medium text-[#e2e8f0] mb-1">内容</label>
                <textarea 
                  id="message-content"
                  v-model="newMessage.content"
                  rows="4"
                  class="w-full bg-white/10 border border-white/20 rounded-lg px-4 py-3 text-white placeholder-white/40 focus:outline-none focus:ring-2 focus:ring-[#ff007f]"
                  placeholder="想说的话..."
                ></textarea>
              </div>
              <div class="flex justify-end">
                <button 
                  class="btn-primary px-6 py-3 rounded-lg hover:scale-105 transition-transform"
                  @click="submitMessage"
                  :disabled="!newMessage.title || !newMessage.content"
                >
                  <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 mr-2 inline" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z" />
                  </svg>
                  发送留言
                </button>
              </div>
            </div>
          </div>
        </div>
        
        <!-- 留言列表 -->
        <div class="max-w-3xl mx-auto">
          <div 
            v-for="message in messages" 
            :key="message.id"
            class="bg-white/5 backdrop-blur-sm rounded-xl p-6 border border-white/10 mb-6 transition-all duration-300 hover:bg-white/10 hover:shadow-xl"
          >
            <div class="flex justify-between items-start mb-3">
              <div>
                <h4 class="text-lg font-semibold text-white">{{ message.title }}</h4>
                <p class="text-sm text-[#e2e8f0]/70">{{ message.author }} · {{ formatDate(message.date) }}</p>
              </div>
              <div class="flex items-center gap-3">
                <button class="text-[#e2e8f0]/70 hover:text-[#ff007f] transition-colors">
                  <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
                  </svg>
                </button>
                <button class="text-[#e2e8f0]/70 hover:text-[#ff007f] transition-colors">
                  <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z" />
                  </svg>
                </button>
              </div>
            </div>
            <p class="text-[#e2e8f0] mb-4">{{ message.content }}</p>
            <div class="flex justify-between items-center">
              <span class="text-xs text-[#e2e8f0]/50">❤️ {{ message.likes }} 喜欢</span>
              <button class="text-sm text-[#00f0ff] hover:underline">回复</button>
            </div>
          </div>
          
          <!-- 分页 -->
          <div class="flex justify-center mt-10">
            <nav class="flex items-center gap-2">
              <button class="px-4 py-2 rounded-lg bg-white/10 text-white hover:bg-white/20 transition-colors disabled:opacity-50" disabled>
                <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
                </svg>
              </button>
              <button class="px-4 py-2 rounded-lg bg-gradient-to-r from-[#ff007f] to-[#00f0ff] text-white">1</button>
              <button class="px-4 py-2 rounded-lg bg-white/10 text-white hover:bg-white/20 transition-colors">2</button>
              <button class="px-4 py-2 rounded-lg bg-white/10 text-white hover:bg-white/20 transition-colors">3</button>
              <span class="text-white">...</span>
              <button class="px-4 py-2 rounded-lg bg-white/10 text-white hover:bg-white/20 transition-colors">5</button>
              <button class="px-4 py-2 rounded-lg bg-white/10 text-white hover:bg-white/20 transition-colors">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
                </svg>
              </button>
            </nav>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { reactive } from 'vue'

// 留言数据接口
interface Message {
  id: number
  title: string
  content: string
  author: string
  date: string
  likes: number
}

// 留言列表数据
const messages: Message[] = [
  {
    id: 1,
    title: '想你的第一天',
    content: '今天分开后，心里一直想着你。你的笑容一直在我脑海里浮现，期待明天能再次见到你。',
    author: '我',
    date: '2024-01-15',
    likes: 12
  },
  {
    id: 2,
    title: '谢谢你的陪伴',
    content: '感谢你一直以来的陪伴和支持，有你的日子每天都很开心。我会永远珍惜我们的感情。',
    author: '亲爱的',
    date: '2024-01-14',
    likes: 24
  },
  {
    id: 3,
    title: '美好的回忆',
    content: '今天整理相册，看到我们一起旅行的照片，想起了很多美好的回忆。期待我们的下一次旅行。',
    author: '我',
    date: '2024-01-10',
    likes: 8
  },
  {
    id: 4,
    title: '生日快乐！',
    content: '亲爱的，生日快乐！希望你的每一天都充满阳光和快乐，我会一直陪在你身边。',
    author: '亲爱的',
    date: '2023-12-20',
    likes: 36
  },
  {
    id: 5,
    title: '周年快乐',
    content: '一周年快乐！这一年是我最幸福的时光，感谢你出现在我的生命中。',
    author: '我',
    date: '2023-12-25',
    likes: 52
  }
]

// 新留言表单数据
const newMessage = reactive({
  title: '',
  content: ''
})

// 格式化日期
const formatDate = (dateString: string) => {
  const date = new Date(dateString)
  const year = date.getFullYear()
  const month = String(date.getMonth() + 1).padStart(2, '0')
  const day = String(date.getDate()).padStart(2, '0')
  return `${year}.${month}.${day}`
}

// 提交留言
const submitMessage = () => {
  if (!newMessage.title || !newMessage.content) return
  
  const message: Message = {
    id: messages.length + 1,
    title: newMessage.title,
    content: newMessage.content,
    author: '我',
    date: new Date().toISOString().split('T')[0] || '',
    likes: 0
  }
  
  messages.unshift(message)
  
  // 重置表单
  newMessage.title = ''
  newMessage.content = ''
  
  // 这里可以添加成功提示
  alert('留言发送成功！')
}
</script>

<style scoped>
/* 页面基础样式 */
.messages-page {
  background-color: #0f172a;
}

/* 表单样式 */
input,
textarea {
  background-color: rgba(255, 255, 255, 0.1) !important;
  border: 1px solid rgba(255, 255, 255, 0.2) !important;
  border-radius: 0.5rem !important;
  padding: 0.75rem 1rem !important;
  color: white !important;
  width: 100% !important;
  transition: all 0.3s ease !important;
}

input::placeholder,
textarea::placeholder {
  color: rgba(255, 255, 255, 0.4) !important;
}

input:focus,
textarea:focus {
  outline: none !important;
  border-color: #ff007f !important;
  box-shadow: 0 0 0 2px rgba(255, 0, 127, 0.2) !important;
}

/* 留言卡片样式 */
.bg-white\/5 {
  background-color: rgba(255, 255, 255, 0.05) !important;
  backdrop-filter: blur(10px) !important;
  border-radius: 1rem !important;
  border: 1px solid rgba(255, 255, 255, 0.1) !important;
  transition: all 0.3s ease !important;
}

.bg-white\/5:hover {
  background-color: rgba(255, 255, 255, 0.1) !important;
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.3), 0 10px 10px -5px rgba(0, 0, 0, 0.2) !important;
  border-color: rgba(255, 0, 127, 0.5) !important;
}

/* 按钮样式 */
button:disabled {
  opacity: 0.5 !important;
  cursor: not-allowed !important;
}

/* 分页按钮样式 */
.flex.justify-center button {
  border-radius: 0.5rem !important;
  padding: 0.5rem 1rem !important;
  transition: all 0.3s ease !important;
}

.flex.justify-center button:not(:disabled):hover {
  background-color: rgba(255, 255, 255, 0.2) !important;
}

/* 响应式样式 */
@media (max-width: 640px) {
  h2 {
    font-size: 2rem !important;
  }
  
  .p-6 {
    padding: 1.25rem !important;
  }
  
  .text-xl {
    font-size: 1.25rem !important;
  }
  
  .flex.justify-between.items-center {
    flex-direction: column !important;
    align-items: flex-start !important;
    gap: 0.5rem !important;
  }
  
  .flex.justify-center.mt-10 button {
    padding: 0.5rem !important;
    min-width: 36px !important;
  }
}
</style>