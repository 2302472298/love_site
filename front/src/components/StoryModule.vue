<script setup lang="ts">
import { ref, onMounted, onBeforeUnmount } from 'vue';

// 故事卡片数据接口 - 增强版
interface StoryCard {
  id: number;
  title: string;
  date: string;
  content: string;
  gradient: string; // 从单一颜色升级为渐变
  borderColor: string;
  accentColor: string;
  icon?: string;
  progress?: number; // 进度值，用于时间线显示
}

// 改进的故事数据 - 使用渐变色彩系统
const stories: StoryCard[] = [
  {
    id: 1,
    title: "命运的相遇",
    date: "2021.05.20",
    content: "那是一个普通的夜晚，却因为你的出现变得不凡。在城市的霓虹中，我们的目光交汇，仿佛整个宇宙都静止了。那一刻，我知道，你就是我一直在寻找的那个人。",
    gradient: 'from-pink-500/30 to-purple-600/30',
    borderColor: '#ec4899',
    accentColor: '#db2777',
    icon: '💫',
    progress: 33
  },
  {
    id: 2,
    title: "共同的旅程",
    date: "2021.06.25 - 至今",
    content: "从相识相知，从朋友到恋人，我们一起经历了无数的星辰昼夜。每一个共同度过的日夜，都成为了我们星辰旅程中璀璨的回忆。",
    gradient: 'from-purple-500/30 to-blue-600/30',
    borderColor: '#8b5cf6',
    accentColor: '#7c3aed',
    icon: '🚀',
    progress: 66
  },
  {
    id: 3,
    title: "未来的约定",
    date: "永远",
    content: "我们的故事还在继续，未来的旅程充满无限可能。无论遇到什么困难，我们都将携手前行，在星际间书写属于我们的浪漫传奇。",
    gradient: 'from-blue-500/30 to-cyan-400/30',
    borderColor: '#3b82f6',
    accentColor: '#2563eb',
    icon: '✨',
    progress: 100
  }
];

// 动画状态管理增强
const visibleStories = ref<number[]>([]);
const titleVisible = ref(false);
const animatedTitles = ref<string[]>(stories.map(s => s.title)); // 始终显示完整标题
const animatedContents = ref<string[]>(stories.map(s => s.content)); // 始终显示完整内容
const progressValues = ref<number[]>(stories.map(() => 0));

// 打字机效果函数 - 简化版本（不再清空初始内容）
const typeWriter = (text: string, index: number, isTitle: boolean) => {
  // 不再清空初始内容，确保文本始终可见
  // 保留函数结构以保持兼容性，但不改变已显示的内容
  const target = isTitle ? animatedTitles : animatedContents;
  if (index >= 0 && index < target.value.length) {
    // 直接设置为完整文本，确保显示
    target.value[index] = text;
  }
};

// 进度条动画
const animateProgress = (index: number) => {
  const targetProgress = stories[index]?.progress ?? 0;
  const duration = 1500; // 动画持续时间
  const startTime = Date.now();
  const startProgress = progressValues.value[index];
  
  const animate = () => {
    const elapsed = Date.now() - startTime;
    const progress = Math.min(elapsed / duration, 1);
    
    // 使用缓动函数使动画更自然
    const easeOutQuad = progress * (2 - progress);
    progressValues.value[index] = (startProgress ?? 0) + (targetProgress - (startProgress ?? 0)) * easeOutQuad;
    
    if (progress < 1) {
      requestAnimationFrame(animate);
    }
  };
  
  requestAnimationFrame(animate);
};

// 增强的滚动监听逻辑
const handleScroll = () => {
  const section = document.querySelector('#story-section.story-section');
  if (section) {
    const rect = section.getBoundingClientRect();
    const isVisible = rect.top < window.innerHeight * 0.9 && rect.bottom > 0; // 更早触发
    
    if (isVisible && !titleVisible.value) {
      titleVisible.value = true;
    }
    
    // 检查每个故事卡片是否可见并触发相应动画
    stories.forEach((story, index) => {
      const card = document.querySelector(`[data-story-index="${index}"]`);
      if (card && !visibleStories.value.includes(index)) {
        const cardRect = card.getBoundingClientRect();
        if (cardRect.top < window.innerHeight * 0.9 && cardRect.bottom > -200) { // 更早触发动画
          visibleStories.value.push(index);
          
          // 直接触发，不再清空文本
          typeWriter(story.title, index, true);
          typeWriter(story.content, index, false);
          
          // 触发进度条动画
          setTimeout(() => animateProgress(index), 500);
        }
      }
    });
  }
};

// 移除未使用的函数

// 组件挂载后添加滚动监听
onMounted(() => {
  // 强制显示标题
  setTimeout(() => {
    titleVisible.value = true;
    // 强制显示所有故事内容
    visibleStories.value = Array.from({ length: stories.length }, (_, i) => i);
    // 确保动画状态数组正确初始化
    stories.forEach((story, index) => {
      animatedTitles.value[index] = story.title;
      animatedContents.value[index] = story.content;
      animateProgress(index);
    });
  }, 100);
  
  // 使用节流优化滚动监听
  let ticking = false;
  const throttledScroll = () => {
    if (!ticking) {
      requestAnimationFrame(() => {
        handleScroll();
        ticking = false;
      });
      ticking = true;
    }
  };
  
  window.addEventListener('scroll', throttledScroll);
});

// 组件卸载前移除滚动监听
onBeforeUnmount(() => {
  window.removeEventListener('scroll', handleScroll);
});
</script>

<template>
  <section id="story-section" class="story-section relative py-16 md:py-24 px-4 md:px-8 lg:px-16 max-w-full mx-auto" style="isolation: isolate;">
    <div class="container mx-auto max-w-7xl">
      <!-- 标题区域 - 增强版 -->
      <div class="text-center mb-16 md:mb-24 title-visible">
        <h2 
          class="text-3xl md:text-5xl font-bold mb-6 transform transition-all duration-1200 opacity-100 translate-y-0"
          style="
            color: #333 !important;
            display: block !important;
            background: none !important;
            -webkit-background-clip: unset !important;
            -webkit-text-fill-color: #333 !important;
            text-shadow: none !important;
            letter-spacing: -0.025em;
          "
        >
          我们的故事
        </h2>
        <!-- 增强的装饰条 -->
        <div class="relative h-1 max-w-3xl mx-auto mb-6">
          <div 
            class="absolute inset-0 bg-gradient-to-r from-transparent via-pink-500 to-transparent transform scale-x-0 transition-all duration-1200 delay-300 origin-left"
            :class="{ 'scale-x-100': titleVisible }"
          ></div>
          <!-- 点缀的亮点 -->
          <div 
            class="absolute left-1/2 top-1/2 -translate-x-1/2 -translate-y-1/2 w-4 h-4 rounded-full bg-pink-500 shadow-glow-pink opacity-0 transition-all duration-700 delay-800"
            :class="{ 'opacity-100 scale-125': titleVisible }"
          ></div>
        </div>
        <p 
          class="text-gray-300 max-w-2xl mx-auto text-sm md:text-base opacity-0 transition-all duration-1000 delay-600"
          :class="{ 'opacity-100 translate-y-0': titleVisible, 'translate-y-4': !titleVisible }"
          style="line-height: 1.8; letter-spacing: 0.02em;"
        >
          一段穿越星空的爱恋，从相遇的那一刻起，便注定不凡
        </p>
      </div>

      <!-- 故事内容区域 - 自适应布局 -->
      <div class="flex flex-col lg:flex-row gap-10 md:gap-16 items-center w-full max-w-7xl mx-auto px-4">
        <!-- 左侧大图 -->
        <div class="lg:w-[55%]">
          <div class="rounded-xl overflow-hidden transform transition-all duration-1000 hover:scale-[1.02] group">
            <!-- 主图片 -->
            <img 
              src="/static/hua.jpg" 
              alt="我们的故事" 
              class="w-full h-[300px] md:h-[450px] lg:h-[550px] object-cover transition-transform duration-700 group-hover:scale-105" 
              loading="lazy"
            />
            
            <!-- 标题标签 -->
            <div class="absolute bottom-6 left-6 right-6 text-white">
              <div class="inline-block px-4 py-2 bg-gradient-to-r from-pink-500 to-purple-600 rounded-full text-sm font-medium shadow-lg backdrop-blur-sm transform transition-all duration-500 hover:scale-105 hover:shadow-xl">
                命运的相遇
              </div>
            </div>
          </div>
        </div>

        <!-- 右侧故事卡片 - 自适应文字块 -->
        <div class="lg:w-[45%] space-y-8 relative w-full h-auto">
          <!-- 装饰性线条 -->
          <div class="absolute left-4 top-0 bottom-0 w-0.5 bg-gradient-to-b from-transparent via-purple-500/50 to-transparent opacity-50"></div>
          
          <div 
            v-for="(story, index) in stories" 
            :key="story.id"
            :data-story-index="index"
            class="relative pl-10 opacity-100 transform translate-x-0 transition-all duration-1000"
            style="transition-delay: 0ms !important;"
          >
            <!-- 时间线圆点 -->
            <div class="absolute left-0 top-0 w-8 h-8 rounded-full flex items-center justify-center bg-gradient-to-br from-gray-900 to-gray-800 border-2" :style="{ borderColor: story.borderColor, boxShadow: `0 0 15px ${story.accentColor}30` }">
              <span class="text-xl">{{ story.icon }}</span>
            </div>
            
            <!-- 精美的卡片组件 -->
              <div class="group relative rounded-xl overflow-hidden shadow-love-card transform transition-all duration-700 bg-white">
              <!-- 卡片背景纹理 -->
              <div class="absolute inset-0 bg-[url('data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iNjAiIGhlaWdodD0iNjAiIHZpZXdCb3g9IjAgMCA2MCA2MCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48ZyBmaWxsPSJub25lIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiPjxwYXRoIGQ9Ik0zNiAxOGMzLjMxNCAwIDYtMi42ODYgNi02cy0yLjY4Ni02LTYtNi02IDIuNjg2LTYgNiAyLjY4NiA2IDYgNnptMCAzMGMzLjMxNCAwIDYtMi42ODYgNi02cy0yLjY4Ni02LTYtNi02IDIuNjg2LTYgNiAyLjY4NiA2IDYgNnptLTE4LTE1YzMuMzE0IDAgNi0yLjY4NiA2LTZzLTIuNjg2LTYtNi02LTYgMi42ODYtNiA2IDIuNjg2IDYgNiA2em0wIDMwYzMuMzE0IDAgNi0yLjY4NiA2LTZzLTIuNjg2LTYtNi02LTYgMi42ODYtNiA2IDIuNjg2IDYgNiA2em0xOC0xNWMwLTguMjg0LTYuNzE2LTE1LTE1LTE1cy0xNSA2LjcxNi0xNSAxNSA2LjcxNiAxNSAxNSAxNSAxNS02LjcxNiAxNS0xNXoiIGZpbGw9IiNmZmYiIGZpbGwtb3BhY2l0eT0iMC4wNCIvPjwvZz48L3N2Zz4=')] opacity-30"></div>
              
              <!-- 装饰性边框 -->
              <div class="absolute inset-0 border border-white/10 rounded-xl pointer-events-none"></div>
              
              <!-- 卡片内容 -->
              <div class="relative p-5 md:p-6 backdrop-blur-sm">
                <!-- 日期标签 - 增强设计 -->
                <div class="flex items-center gap-2 mb-4">
                  <span class="text-xs font-medium rounded-full px-3 py-1.5 text-white bg-opacity-90 transform transition-all duration-500 hover:scale-105" 
                    :style="{ backgroundColor: story.accentColor, boxShadow: `0 2px 10px ${story.accentColor}50` }">
                    {{ story.date }}
                  </span>
                  
                  <!-- 进度指示器 -->
                  <div class="ml-auto flex-1 max-w-[120px]">
                    <div class="h-1.5 bg-gray-700/50 rounded-full overflow-hidden">
                      <div 
                        class="h-full rounded-full transition-all duration-1500 ease-out"
                        :style="{ width: `${progressValues[index]}%`, backgroundColor: story.accentColor, boxShadow: `0 0 10px ${story.accentColor}` }"
                      ></div>
                    </div>
                  </div>
                </div>
                
                <!-- 标题 - 带打字机效果 -->
                <h3 class="text-xl sm:text-2xl font-bold mb-4 transform transition-transform duration-500 group-hover:translate-x-1 relative z-10" style="color: #333 !important; display: block !important; line-height: 1.4 !important;">
                  <span>{{ animatedTitles[index] }}</span>
                </h3>
                
                <!-- 内容 - 带打字机效果 -->
                <p class="text-sm leading-relaxed relative z-10" style="color: #555 !important; line-height: 1.8; letter-spacing: 0.02em; display: block !important; overflow: visible !important; white-space: normal !important;">
                  {{ animatedContents[index] }}
                </p>
              </div>
              
              <!-- 悬浮光晕效果 -->
              <div class="absolute -inset-1 bg-gradient-to-r from-transparent via-purple-500/30 to-transparent opacity-0 blur-sm group-hover:opacity-100 transition-opacity duration-700 rounded-xl"></div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* 增强的暗色背景 - 多层次视觉效果 */
#story-section.story-section {
  background-color: #f9f9f9 !important;
  position: relative !important;
  overflow: visible !important;
  z-index: 1 !important;
  isolation: isolate !important;
  max-width: 100% !important;
  margin: 0 auto !important;
}

/* 增强的背景星光粒子效果 - 多层次、动态分布 */
#story-section.story-section::before {
  content: '' !important;
  position: absolute !important;
  top: 0 !important;
  left: 0 !important;
  right: 0 !important;
  bottom: 0 !important;
  background: none !important;
  pointer-events: none !important;
  z-index: 0 !important;
  opacity: 0;
}

/* 动态流动的背景效果 */
#story-section.story-section::after {
  content: '' !important;
  position: absolute !important;
  top: 0 !important;
  left: 0 !important;
  right: 0 !important;
  bottom: 0 !important;
  background: none !important;
  pointer-events: none !important;
  z-index: 0 !important;
  opacity: 0;
}

/* 星光闪烁动画 - 更自然的闪烁效果 */
@keyframes twinkle {
  0%, 100% { opacity: 0.5; }
  20% { opacity: 0.8; }
  40% { opacity: 0.6; }
  60% { opacity: 0.9; }
  80% { opacity: 0.7; }
}

/* 背景流动动画 */
@keyframes flow {
  0% { background-position: 0% 0%; }
  50% { background-position: 100% 100%; }
  100% { background-position: 0% 0%; }
}

/* 脉冲动画 */
@keyframes pulse-slow {
  0%, 100% { opacity: 0.7; }
  50% { opacity: 0.4; }
}

/* 闪烁动画 - 用于打字机效果 */
@keyframes blink {
  0%, 100% { opacity: 1; }
  50% { opacity: 0; }
}

/* 自定义卡片阴影 */
.shadow-love-card {
  box-shadow: 
    0 10px 30px -5px rgba(0, 0, 0, 0.3),
    0 4px 20px -4px rgba(0, 0, 0, 0.2),
    0 0 0 1px rgba(255, 255, 255, 0.05);
}

/* 发光效果 */
.shadow-glow-pink {
  box-shadow: 0 0 20px rgba(236, 72, 153, 0.6);
}

/* 确保内容在背景之上 */
#story-section.story-section > * {
  position: relative !important;
  z-index: 1 !important;
}

/* 滚动条美化 */
.story-section ::-webkit-scrollbar {
  width: 6px;
  height: 6px;
}

.story-section ::-webkit-scrollbar-track {
  background: rgba(255, 255, 255, 0.05);
  border-radius: 3px;
}

.story-section ::-webkit-scrollbar-thumb {
  background: rgba(236, 72, 153, 0.5);
  border-radius: 3px;
  transition: background 0.3s ease;
}

.story-section ::-webkit-scrollbar-thumb:hover {
  background: rgba(236, 72, 153, 0.7);
}

/* 动画类 */
.animate-blink {
  animation: blink 1s step-end infinite;
}

.animate-pulse-slow {
  animation: pulse-slow 4s cubic-bezier(0.4, 0, 0.6, 1) infinite;
}

/* 确保页面平滑滚动 */
html {
  scroll-behavior: smooth;
}

/* 响应式调整 */
@media (max-width: 1024px) {
  #story-section.story-section {
    background-size: 100% 100% !important;
    background-color: #f9f9f9 !important;
  }
  
  #story-section.story-section::before {
    display: none;
  }
  
  #story-section.story-section h2 {
    font-size: 2rem !important;
    color: #333 !important;
  }
  
  .story-card h3 {
    font-size: 1.3rem !important;
    color: #333 !important;
  }
  
  .story-card p {
    color: #555 !important;
  }
}

@media (max-width: 640px) {
  #story-section.story-section {
    background-size: 100% 100% !important;
    background-color: #f9f9f9 !important;
  }
  
  #story-section.story-section::before {
    display: none;
  }
  
  #story-section.story-section h2 {
    font-size: 1.8rem !important;
    color: #333 !important;
  }
  
  .story-card {
    padding: 1.5rem !important;
    background-color: white !important;
  }
  
  .story-card h3 {
    font-size: 1.2rem !important;
    color: #333 !important;
  }
  
  .story-card p {
    color: #555 !important;
    font-size: 0.9rem !important;
  }
}
</style>