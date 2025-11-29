<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { storyApi } from '../services/api'

// 定义时间线项目接口
interface TimelineItem {
  id: number
  date: string
  title: string
  description: string
  icon: string
  side: string
}

// 响应式数据
const timelineItems = ref<TimelineItem[]>([])
const loading = ref(true)
const error = ref<string | null>(null)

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

// 从API获取时间线数据
const fetchTimelineItems = async () => {
  try {
    loading.value = true
    error.value = null
    
    const response = await storyApi.getAll()
    
    // 定义后端返回的数据类型
    interface BackendStoryTimeline {
      id: number
      date: string
      title: string
      description?: string
      icon?: string
    }
    
    // 转换后端数据格式（下划线转驼峰，添加side属性）
    timelineItems.value = response.map((item: BackendStoryTimeline, index: number) => ({
      id: item.id,
      date: formatDate(item.date),
      title: item.title,
      description: item.description || '',
      icon: item.icon || 'fas fa-calendar-alt',
      side: index % 2 === 0 ? 'left' : 'right' // 交替排列左右两侧
    }))
    
  } catch (err) {
    console.error('Failed to fetch timeline items:', err)
    error.value = '获取时间线数据失败，请稍后重试'
    
    // 提供默认数据作为后备
    timelineItems.value = [
      {
        id: 1,
        date: '2021.02.14',
        title: '初次相遇',
        description: '在一个星光璀璨的夜晚，我们在天文馆偶然相遇，共同仰望星空的那一刻，命运的齿轮开始转动。',
        icon: 'fas fa-heart',
        side: 'left'
      },
      {
        id: 2,
        date: '2021.03.08',
        title: '第一次约会',
        description: '我们一起去看了《星际穿越》，电影结束后，你说想和我一起探索宇宙的奥秘，那一刻我知道我找到了对的人。',
        icon: 'fas fa-film',
        side: 'right'
      }
    ]
  } finally {
    loading.value = false
  }
}

// 组件挂载时获取数据
onMounted(() => {
  fetchTimelineItems()
})
</script>

<template>
  <div class="relative">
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
        @click="fetchTimelineItems"
        class="px-6 py-2 bg-primary hover:bg-primary/80 text-white rounded-md transition-colors"
      >
        重试
      </button>
    </div>
    
    <!-- 无数据状态 -->
    <div v-else-if="timelineItems.length === 0" class="text-center py-16">
      <p class="text-white/70">暂无时间线数据</p>
    </div>
    
    <!-- 时间线内容 -->
    <template v-else>
      <!-- 时间线中心线 -->
      <div class="absolute left-1/2 transform -translate-x-1/2 h-full w-0.5 bg-gradient-to-b from-primary via-primary/70 to-primary/40 shadow-lg shadow-primary/30"></div>
      
      <!-- 时间线项目 -->
      <div class="space-y-20">
        <div 
          v-for="(item, index) in timelineItems" 
          :key="item.id"
          class="relative"
          :style="{ '--item-index': index }"
        >
          <!-- 时间点圆圈 -->
          <div class="absolute left-1/2 top-0 transform -translate-x-1/2 -translate-y-1/4 w-12 h-12 rounded-full bg-gradient-to-br from-primary to-primary/70 shadow-lg shadow-primary/30 flex items-center justify-center z-10 transition-all duration-700 hover:scale-125 hover:shadow-primary/50">
            <i :class="[item.icon, 'text-white', 'text-xl', 'transition-transform', 'duration-700', 'hover:rotate-360']"></i>
            
            <!-- 脉冲效果 -->
            <div class="absolute inset-0 rounded-full bg-primary/50 animate-ping opacity-75"></div>
            <div class="absolute inset-0 rounded-full bg-primary/30 animate-ping opacity-75 delay-200"></div>
          </div>
          
          <!-- 时间点与内容卡片的连接线 -->
          <div 
            :class="[
              'absolute',
              'top-0',
              'transform',
              '-translate-y-1/4',
              'h-0.5',
              'bg-gradient-to-r',
              item.side === 'left' ? 'from-primary/80 to-transparent' : 'from-transparent to-primary/80',
              'left-1/2',
              item.side === 'left' ? 'md:-translate-x-1/2 w-[calc(50%-2rem)]' : 'md:-translate-x-1/2 md:w-[calc(50%-2rem)]',
              'w-[calc(50%-2rem)]',
              'z-20',
              'shadow-md',
              'shadow-primary/20',
              'transition-all',
              'duration-500',
              'hover:opacity-100',
              'hover:shadow-primary/40'
            ]"
          ></div>
          
          <!-- 图片展示区域 - 移到内容卡片外部，按照文字显示区域形成拼图效果 -->
          <div 
            :class="[
              'absolute',
              'top-0',
              'transform',
              item.id === 1 ? 'translate-y-[calc(-25%+20px)]' : '-translate-y-1/4',
              item.side === 'left' ? 'right-0 md:right-auto md:left-[calc(50%+4.3rem)]' : 'left-0 md:left-auto md:right-[calc(50%+4.3rem)]',
              'w-full',
              'md:w-[calc(34.32%-2rem)]',
              'h-[215px]',
              'z-10',
              'transition-all',
              'duration-700',
              'opacity-0',
              'md:opacity-100',
              'hover:scale-[1.05]'
            ]"
          >
            <div class="rounded-lg overflow-hidden border border-white/10 shadow-lg shadow-purple-500/10 aspect-square relative group">
              <!-- 使用static目录中的实际图片 -->
              <img 
                :src="`/static/${item.id % 3 === 0 ? 'hua.jpg' : item.id % 3 === 1 ? 'hua2.jpg' : 'xianhua.jpg'}`" 
                alt="回忆照片" 
                class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-110"
                loading="lazy"
              />
              <!-- 图片悬停效果 -->
              <div class="absolute inset-0 bg-gradient-to-t from-black/70 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500 flex items-end justify-center pb-4 transform translate-y-2.5 translate-x-1.25">
                <span class="text-white text-sm backdrop-blur-sm bg-black/30 px-3 py-1 rounded-full">美好回忆</span>
              </div>
            </div>
          </div>
          
          <!-- 内容卡片 -->
          <div 
            :class="[
              'relative',
              'ml-auto',
              item.side === 'left' ? 'md:mr-auto md:ml-0' : '',
              'w-full',
              'md:w-[calc(50%-2rem)]',
              'p-6 md:p-8',
              'transition-all',
              'duration-700',
              'relative',
              'overflow-hidden',
              'bg-gradient-to-br from-indigo-900/40 to-purple-900/30',
              'border border-white/10',
              'rounded-xl',
              'backdrop-blur-md',
              'shadow-xl',
              'shadow-purple-500/10',
              'hover:shadow-purple-500/20',
              'hover:border-white/20',
              'hover:scale-[1.02]'
            ]"
          >
            <!-- 星空背景粒子 -->
            <div class="absolute inset-0 overflow-hidden -z-10">
              <div v-for="n in 20" :key="n" class="absolute rounded-full bg-white opacity-30 animate-twinkle" :style="{
                top: `${Math.random() * 100}%`,
                left: `${Math.random() * 100}%`,
                width: `${Math.random() * 3 + 1}px`,
                height: `${Math.random() * 3 + 1}px`,
                animationDelay: `${Math.random() * 3}s`,
                animationDuration: `${Math.random() * 3 + 2}s`
              }"></div>
            </div>
            
            <!-- 背景光效 -->
            <div class="absolute inset-0 bg-gradient-to-br from-primary/10 to-transparent rounded-xl transform scale-110 opacity-0 hover:opacity-100 transition-all duration-700 -z-10"></div>
            
            <!-- 装饰光线 -->
            <div 
              :class="[
                'absolute',
                item.side === 'left' ? 'right-0 md:-right-3' : 'left-0 md:-left-3',
                'top-1/2',
                'transform',
                '-translate-y-1/2',
                'w-6',
                'h-6',
                'bg-gradient-to-br from-primary/30 to-primary/5',
                'shadow-lg shadow-primary/20',
                'backdrop-blur-md',
                'rotate-45',
                'transition-all',
                'duration-500',
                'hover:scale-150',
                'hover:shadow-primary/40',
                'hover:opacity-100'
              ]"
            ></div>
            
            <!-- 日期 -->
            <div class="text-primary/80 font-orbitron mb-3 text-sm md:text-base inline-block group">
              <span class="relative">
                {{ item.date }}
                <span class="absolute inset-x-0 bottom-0 h-0.5 bg-gradient-to-r from-primary to-transparent transform scale-x-0 group-hover:scale-x-100 transition-transform duration-500"></span>
              </span>
            </div>
            
            <!-- 标题 -->
            <h3 class="font-orbitron font-bold text-2xl md:text-3xl text-white mb-4 text-shadow-lg transform transition-transform duration-500 hover:translate-x-2">{{ item.title }}</h3>
            
            <!-- 文本描述区域 -->
            <div>
              <p class="text-white/80 font-inter leading-relaxed transform transition-all duration-500 hover:text-white">
                <span class="inline-block opacity-90 hover:opacity-100 transition-opacity duration-500">
                  {{ item.description }}
                </span>
              </p>
            </div>
          </div>
        </div>
      </div>
    </template>
  </div>
</template>

<style scoped>
/* 响应式调整 */
@media (max-width: 768px) {
  .space-y-20 > div > div {
    margin-left: 2rem !important;
    margin-right: 0 !important;
    width: calc(100% - 4rem) !important;
  }
  
  .space-y-20 > div > div > div:last-child {
    left: -12px !important;
    right: auto !important;
    transform: translateY(-50%) rotate(45deg) !important;
  }
  
  /* 移动设备上隐藏水平连接线 */
  .space-y-20 > div > div:nth-child(2) {
    display: none;
  }
}

/* 动画效果 */
.space-y-20 > div {
  opacity: 0;
  transform: translateY(30px);
  animation: fadeInUp 0.8s ease forwards;
}

/* 动态添加动画延迟，适应任意数量的项目 */
.space-y-20 > div:nth-child(n) { 
  animation-delay: calc(var(--item-index) * 0.2s); 
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* 加载动画样式增强 */
.animate-spin {
  animation: spin 1s linear infinite;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

/* 脉冲动画 */
.animate-ping {
  animation: ping 2s cubic-bezier(0, 0, 0.2, 1) infinite;
}

@keyframes ping {
  75%, 100% {
    transform: scale(2);
    opacity: 0;
  }
}

.delay-200 {
  animation-delay: 0.2s;
}

/* 星星闪烁动画 */
.animate-twinkle {
  animation: twinkle 3s ease-in-out infinite;
}

@keyframes twinkle {
  0%, 100% {
    opacity: 0.3;
    transform: scale(1);
  }
  50% {
    opacity: 0.8;
    transform: scale(1.2);
  }
}

/* 增强文本阴影 */
.text-shadow-lg {
  text-shadow: 0 0 10px rgba(255, 0, 255, 0.3), 0 0 20px rgba(255, 0, 255, 0.2);
}
</style>