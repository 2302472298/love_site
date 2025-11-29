<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import GalleryImage from './GalleryImage.vue'
import ImageViewer from './ImageViewer.vue'
import { galleryApi } from '../services/api'

// 定义记忆画廊图片接口
interface GalleryImage {
  id: number
  imageUrl: string
  title: string
  category: string
}

// 响应式数据
const galleryImages = ref<GalleryImage[]>([])
const loading = ref(true)
const error = ref<string | null>(null)

// 分类过滤逻辑
const selectedCategory = ref('all')
const viewerVisible = ref(false)
const currentImage = ref({
  url: '',
  title: ''
})

// 从API获取记忆画廊数据
const fetchGalleryImages = async () => {
  try {
    loading.value = true
    error.value = null
    
    const response = await galleryApi.getAll()
    
    // 定义后端返回的数据类型
    interface BackendGalleryImage {
      id: number
      image_url: string
      title: string
      category: string
    }
    
    // 转换后端数据格式（下划线转驼峰）
    galleryImages.value = response.map((item: BackendGalleryImage) => ({
      id: item.id,
      imageUrl: item.image_url || 'https://picsum.photos/800/600',
      title: item.title,
      category: item.category || 'other'
    }))
    
  } catch (err) {
    console.error('Failed to fetch gallery images:', err)
    error.value = '获取记忆画廊数据失败，请稍后重试'
    
    // 提供默认数据作为后备
    galleryImages.value = [
      {
        id: 1,
        imageUrl: 'https://picsum.photos/id/1001/800/800',
        title: '海边日落',
        category: 'travel'
      },
      {
        id: 2,
        imageUrl: 'https://picsum.photos/id/1002/800/800',
        title: '山巅云海',
        category: 'travel'
      }
    ]
  } finally {
    loading.value = false
  }
}

// 计算分类后的图片
const filteredImages = computed(() => {
  if (selectedCategory.value === 'all') {
    return galleryImages.value
  }
  return galleryImages.value.filter(image => image.category === selectedCategory.value)
})

// 提取所有分类
const categories = computed(() => {
  const uniqueCategories = [...new Set(galleryImages.value.map(image => image.category))]
  return [{ value: 'all', label: '全部' }, ...uniqueCategories.map(category => ({
    value: category,
    label: getCategoryLabel(category)
  }))]
})

// 分类标签映射
const getCategoryLabel = (category: string): string => {
  const categoryMap: Record<string, string> = {
    'meet': '相遇',
    'date': '约会',
    'travel': '旅行',
    'celebration': '庆祝',
    'other': '其他'
  }
  return categoryMap[category] || category
}

// 组件挂载时获取数据
onMounted(() => {
  fetchGalleryImages()
})

// 切换分类
const setCategory = (category: string) => {
  selectedCategory.value = category
}

// 打开图片查看器
const openImageViewer = (imageUrl: string, title: string) => {
  try {
    currentImage.value = {
      url: imageUrl,
      title: title
    }
    viewerVisible.value = true
  } catch (error) {
    console.error('Error opening image viewer:', error)
    // 可以在这里添加用户友好的错误提示
  }
}

// 关闭图片查看器
const closeImageViewer = () => {
  viewerVisible.value = false
}
</script>

<template>
  <div>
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
        @click="fetchGalleryImages"
        class="px-6 py-2 bg-primary hover:bg-primary/80 text-white rounded-md transition-colors"
      >
        重试
      </button>
    </div>
    
    <!-- 内容区域 -->
    <template v-else>
      <!-- 分类过滤器 -->
      <div class="flex flex-wrap justify-center gap-3 mb-12">
        <button
          v-for="category in categories"
          :key="category.value"
          class="px-5 py-2 rounded-full transition-all duration-300 font-orbitron text-sm relative overflow-hidden"
          :class="{
            'bg-gradient-to-r from-[#ff007f] to-[#cc0066] text-white shadow-lg shadow-[#ff007f]/20': selectedCategory === category.value,
            'bg-white/5 text-white/80 border border-white/10 hover:bg-white/10 hover:border-[#ff007f]/50': selectedCategory !== category.value
          }"
          @click="setCategory(category.value)"
        >
          {{ category.label }}
          <span v-if="selectedCategory === category.value" class="absolute inset-0 bg-white opacity-10 animate-pulse rounded-full"></span>
        </button>
      </div>
      
      <!-- 图片网格 -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
        <GalleryImage
          v-for="image in filteredImages"
          :key="image.id"
          :image-url="image.imageUrl"
          :title="image.title"
          :category="image.category"
          @view="openImageViewer"
        />
      </div>
      
      <!-- 无图片提示 -->
      <div v-if="filteredImages.length === 0" class="text-center py-16">
        <p class="text-white/70">该分类下暂无图片</p>
      </div>
    </template>
    
    <!-- 图片查看器 -->
    <ImageViewer
      :visible="viewerVisible"
      :image-url="currentImage.url"
      :title="currentImage.title"
      @close="closeImageViewer"
    />
  </div>
</template>

<style scoped>
/* 响应式调整 */
@media (max-width: 640px) {
  .grid {
    grid-template-columns: 1fr;
    gap: 4;
  }
}

@media (max-width: 768px) {
  .grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

/* 加载动画样式 */
.animate-spin {
  animation: spin 1s linear infinite;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}
</style>