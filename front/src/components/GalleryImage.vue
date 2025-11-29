<script setup lang="ts">
import { ref } from 'vue'

// 组件属性
interface Props {
  imageUrl: string
  title: string
  category: string
}

const props = withDefaults(defineProps<Props>(), {
  imageUrl: '',
  title: '',
  category: ''
})

// 定义事件
const emit = defineEmits<{
  view: [imageUrl: string, title: string]
}>()

// 状态
const isHovered = ref(false)

// 查看图片详情
const viewImage = () => {
  try {
    emit('view', props.imageUrl, props.title)
  } catch (error) {
    console.error('Error emitting view event:', error)
    // 可以在这里添加用户友好的错误提示
  }
}
</script>

<template>
  <div 
    class="relative group overflow-hidden rounded-xl shadow-lg cursor-pointer transition-all duration-500"
    :class="{
      'transform hover:-translate-y-2 hover:shadow-xl hover:shadow-primary/20': isHovered
    }"
    @mouseenter="isHovered = true"
    @mouseleave="isHovered = false"
    @click="viewImage"
  >
    <!-- 图片容器 -->
    <div class="relative w-full aspect-square overflow-hidden">
      <img 
        :src="imageUrl" 
        :alt="title"
        class="w-full h-full object-cover transition-transform duration-700 ease-out transform"
        :class="{ 'scale-110': isHovered }"
        loading="lazy"
      />
      
      <!-- 渐变叠加层 -->
      <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-black/30 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
      
      <!-- 分类标签 -->
      <div class="absolute top-4 left-4 px-3 py-1 bg-primary/80 rounded-full text-white text-xs font-orbitron backdrop-blur-sm opacity-0 group-hover:opacity-100 transition-all duration-500 transform translate-y-2 group-hover:translate-y-0">
        {{ category }}
      </div>
      
      <!-- 查看按钮 -->
      <div class="absolute inset-0 flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity duration-500">
        <div class="w-16 h-16 rounded-full bg-white/20 backdrop-blur-sm flex items-center justify-center transform scale-90 group-hover:scale-100 transition-all duration-300">
          <i class="fas fa-search-plus text-white text-2xl"></i>
        </div>
      </div>
    </div>
    
    <!-- 图片标题 -->
    <div class="absolute bottom-0 left-0 right-0 p-4 translate-y-2 group-hover:translate-y-0 transition-all duration-500">
      <h3 class="font-orbitron font-medium text-white text-shadow text-sm md:text-base">{{ title }}</h3>
    </div>
  </div>
</template>

<style scoped>
/* 动画效果 */
.group {
  animation: fadeIn 0.5s ease-in-out;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>