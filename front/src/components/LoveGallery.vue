<template>
  <div class="love-gallery mb-8">
    <h2 class="text-2xl font-bold mb-6 text-center text-white text-shadow">我们的回忆相册</h2>
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
      <div 
        v-for="(photo, index) in photos" 
        :key="index"
        class="gallery-item relative overflow-hidden rounded-xl shadow-md cursor-pointer transition-all duration-300 hover:shadow-xl hover:scale-[1.02]"
        @click="openPhoto(index)"
      >
        <img 
          :src="photo.url" 
          :alt="photo.alt" 
          class="w-full h-64 object-cover transition-transform duration-500 hover:scale-110"
          loading="lazy"
        />
        <div v-if="photo.description" class="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-black/70 to-transparent p-4">
          <p class="text-white text-sm">{{ photo.description }}</p>
        </div>
        <div class="absolute top-2 right-2 bg-white/20 text-xs px-2 py-1 rounded-full backdrop-blur-sm text-white">
          {{ index + 1 }}/{{ photos.length }}
        </div>
      </div>
    </div>
    
    <!-- 图片查看器模态框 -->
    <div v-if="selectedPhoto !== null" class="fixed inset-0 bg-black/90 z-50 flex items-center justify-center p-4" @click="closePhoto">
      <div class="max-w-4xl max-h-[90vh] relative" @click.stop>
        <img 
          :src="photos[selectedPhoto]?.url" 
          :alt="photos[selectedPhoto]?.alt" 
          class="max-w-full max-h-[80vh] object-contain rounded-lg"
        />
        <button class="absolute top-4 right-4 text-white text-4xl hover:text-gray-300 transition-colors" @click="closePhoto" aria-label="关闭">
          ×
        </button>
        <div class="absolute bottom-4 left-0 right-0 text-center">
          <p class="text-white text-lg">{{ photos[selectedPhoto]?.description || photos[selectedPhoto]?.alt }}</p>
        </div>
        <button 
          class="absolute left-4 top-1/2 -translate-y-1/2 bg-white/20 text-white p-2 rounded-full backdrop-blur-sm hover:bg-white/40 transition-colors"
          @click="prevPhoto"
          :disabled="selectedPhoto === 0"
          aria-label="上一张"
        >
          ←
        </button>
        <button 
          class="absolute right-4 top-1/2 -translate-y-1/2 bg-white/20 text-white p-2 rounded-full backdrop-blur-sm hover:bg-white/40 transition-colors"
          @click="nextPhoto"
          :disabled="selectedPhoto === photos.length - 1"
          aria-label="下一张"
        >
          →
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue';

// 照片数据（可以从props传入或从后端获取）
const photos = ref([
  {
    url: '/static/hua.jpg',
    alt: '美丽的花朵',
    description: '第一次送你的花'
  },
  {
    url: '/static/hua2.jpg',
    alt: '浪漫时刻',
    description: '我们的浪漫时光'
  },
  {
    url: '/static/xianhua.jpg',
    alt: '鲜花束',
    description: '情人节的惊喜'
  },
  {
    url: '/static/hua.jpg',
    alt: '幸福瞬间',
    description: '记录美好回忆'
  },
  {
    url: '/static/hua2.jpg',
    alt: '温馨时刻',
    description: '在一起的温馨时光'
  },
  {
    url: '/static/xianhua.jpg',
    alt: '爱的礼物',
    description: '爱的见证'
  }
]);

const selectedPhoto = ref<number | null>(null);

// 打开照片
const openPhoto = (index: number) => {
  selectedPhoto.value = index;
  document.body.style.overflow = 'hidden';
};

// 关闭照片
const closePhoto = () => {
  selectedPhoto.value = null;
  document.body.style.overflow = '';
};

// 上一张
const prevPhoto = () => {
  if (selectedPhoto.value !== null && selectedPhoto.value > 0) {
    selectedPhoto.value--;
  }
};

// 下一张
const nextPhoto = () => {
  if (selectedPhoto.value !== null && selectedPhoto.value < photos.value.length - 1) {
    selectedPhoto.value++;
  }
};

// 键盘导航
const handleKeydown = (event: KeyboardEvent) => {
  if (selectedPhoto.value === null) return;
  
  switch (event.key) {
    case 'ArrowLeft':
      prevPhoto();
      event.preventDefault();
      break;
    case 'ArrowRight':
      nextPhoto();
      event.preventDefault();
      break;
    case 'Escape':
      closePhoto();
      event.preventDefault();
      break;
  }
};

// 监听键盘事件
onMounted(() => {
  window.addEventListener('keydown', handleKeydown);
});

// 移除键盘事件监听
onUnmounted(() => {
  window.removeEventListener('keydown', handleKeydown);
});
</script>

<style scoped>
.gallery-item {
  aspect-ratio: 16/9;
}

.gallery-item img {
  width: 100%;
  height: 100%;
  transition: all 0.5s ease;
}

/* 键盘导航样式 */
button:disabled {
  opacity: 0.3;
  cursor: not-allowed;
}

/* 加载动画 */
.gallery-item img {
  background: linear-gradient(90deg, rgba(255,255,255,0.05) 25%, rgba(255,255,255,0.1) 50%, rgba(255,255,255,0.05) 75%);
  background-size: 200% 100%;
  animation: loading 1.5s infinite;
}

@keyframes loading {
  0% {
    background-position: 200% 0;
  }
  100% {
    background-position: -200% 0;
  }
}

/* 模态框动画 */
.fixed {
  animation: fadeIn 0.3s ease;
}

@keyframes fadeIn {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}

.fixed .max-w-4xl {
  animation: scaleIn 0.3s ease;
}

@keyframes scaleIn {
  from {
    transform: scale(0.9);
    opacity: 0;
  }
  to {
    transform: scale(1);
    opacity: 1;
  }
}
</style>