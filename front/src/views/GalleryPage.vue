<template>
  <div class="gallery-page">
    <section id="gallery" class="py-20 relative overflow-hidden" style="isolation: isolate;">
      <div class="absolute inset-0 z-0">
        <div class="absolute inset-0 bg-gradient-to-b from-[#0f172a]/80 to-[#1e1b4b]/90"></div>
      </div>
      
      <div class="container mx-auto px-4 z-10">
        <!-- 标题区域 -->
        <div class="text-center mb-16">
          <div class="inline-block mb-6">
            <h2 class="text-[clamp(2rem,5vw,3.5rem)] font-bold text-white mb-4">记忆画廊</h2>
            <div class="h-1 w-32 bg-gradient-to-r from-[#ff007f] to-[#00f0ff] mx-auto"></div>
          </div>
          <p class="text-[clamp(1rem,2vw,1.25rem)] text-[#e2e8f0] max-w-2xl mx-auto">
            一张张照片，记录着我们在一起的每一个美好瞬间，让这些回忆永远珍藏在我们心中
          </p>
        </div>
        
        <!-- 相册分类 -->
        <div class="flex flex-wrap justify-center gap-4 mb-12">
          <button 
            v-for="album in albums" 
            :key="album"
            :class="['px-5 py-2 rounded-full transition-all duration-300', 
                     selectedAlbum === album ? 
                     'bg-gradient-to-r from-[#ff007f] to-[#00f0ff] text-white font-medium' : 
                     'bg-white/10 text-white hover:bg-white/20']"
            @click="selectedAlbum = album"
          >
            {{ album }}
          </button>
        </div>
        
        <!-- 照片网格 -->
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
          <div 
            v-for="photo in filteredPhotos" 
            :key="photo.id"
            class="photo-card group relative overflow-hidden rounded-lg cursor-pointer transition-all duration-500 hover:shadow-xl"
            @click="openPhotoModal(photo)"
          >
            <img 
              :src="photo.image" 
              :alt="photo.title" 
              class="w-full h-64 object-cover transition-transform duration-700 group-hover:scale-110"
            />
            <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-black/40 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex flex-col justify-end p-5">
              <h3 class="text-white text-lg font-semibold mb-1">{{ photo.title }}</h3>
              <p class="text-white/80 text-sm">{{ photo.date }} · {{ photo.location }}</p>
            </div>
            <!-- 悬停时显示的放大图标 -->
            <div class="absolute inset-0 flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity duration-300">
              <div class="bg-white/30 backdrop-blur-sm rounded-full p-3 transform scale-90 group-hover:scale-100 transition-transform duration-300">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
                </svg>
              </div>
            </div>
          </div>
        </div>
        
        <!-- 加载更多按钮 -->
        <div class="text-center mt-12">
          <button class="btn-primary px-8 py-3 rounded-full hover:scale-105 transition-transform">
            加载更多照片
          </button>
        </div>
      </div>
      
      <!-- 照片查看模态框 -->
      <div v-if="selectedPhoto" class="fixed inset-0 bg-black/90 z-50 flex items-center justify-center p-4" @click.self="closePhotoModal">
        <div class="relative max-w-5xl w-full">
          <button class="absolute -top-12 right-0 text-white hover:text-[#ff007f] transition-colors z-10" @click="closePhotoModal">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-8 w-8" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
          <div class="bg-white/5 backdrop-blur-sm rounded-xl overflow-hidden border border-white/10">
            <div class="aspect-w-16 aspect-h-9 relative">
              <img 
                :src="selectedPhoto.image" 
                :alt="selectedPhoto.title" 
                class="w-full h-full object-contain"
              />
            </div>
            <div class="p-6">
              <h3 class="text-2xl font-bold text-white mb-2">{{ selectedPhoto.title }}</h3>
              <div class="flex flex-wrap gap-4 mb-4 text-[#e2e8f0]/80">
                <span><svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4 inline mr-1" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
                </svg>{{ selectedPhoto.date }}</span>
                <span><svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4 inline mr-1" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                </svg>{{ selectedPhoto.location }}</span>
              </div>
              <p class="text-[#e2e8f0]">{{ selectedPhoto.description }}</p>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'

// 照片数据接口
interface Photo {
  id: number
  title: string
  description: string
  image: string
  date: string
  location: string
  album: string
}

// 相册分类
const albums = ['全部', '约会', '旅行', '生日', '节日', '日常']
const selectedAlbum = ref('全部')

// 选中的照片
const selectedPhoto = ref<Photo | null>(null)

// 照片数据
const photos: Photo[] = [
  {
    id: 1,
    title: '初次约会',
    description: '在那家温馨的咖啡馆，我们聊了很多，从兴趣爱好到人生理想，仿佛有说不完的话题。',
    image: 'https://via.placeholder.com/400x300?text=Love+1',
    date: '2022.12.25',
    location: '街角咖啡馆',
    album: '约会'
  },
  {
    id: 2,
    title: '海边漫步',
    description: '金色的沙滩，蔚蓝的大海，和你一起看日落，是我最幸福的时刻之一。',
    image: 'https://via.placeholder.com/400x300?text=Love+2',
    date: '2023.05.01',
    location: '三亚海滩',
    album: '旅行'
  },
  {
    id: 3,
    title: '生日惊喜',
    description: '为你准备了一个特别的生日派对，看到你开心的笑容，我也感到无比幸福。',
    image: 'https://via.placeholder.com/400x300?text=Love+3',
    date: '2023.06.15',
    location: '家里',
    album: '生日'
  },
  {
    id: 4,
    title: '情人节晚餐',
    description: '精心准备的烛光晚餐，浪漫的氛围让我们的感情更加深厚。',
    image: 'https://via.placeholder.com/400x300?text=Love+4',
    date: '2023.02.14',
    location: '法式餐厅',
    album: '节日'
  },
  {
    id: 5,
    title: '一起做饭',
    description: '周末的早晨，我们一起在厨房做早餐，简单却温馨的时光。',
    image: 'https://via.placeholder.com/400x300?text=Love+5',
    date: '2023.09.10',
    location: '家里',
    album: '日常'
  },
  {
    id: 6,
    title: '游乐园之旅',
    description: '像孩子一样在游乐园玩耍，过山车、旋转木马，留下了许多欢乐的回忆。',
    image: 'https://via.placeholder.com/400x300?text=Love+6',
    date: '2023.10.01',
    location: '欢乐谷',
    album: '约会'
  },
  {
    id: 7,
    title: '雪山风景',
    description: '第一次一起看雪，纯白的世界里，我们的手紧紧相握。',
    image: 'https://via.placeholder.com/400x300?text=Love+7',
    date: '2023.12.30',
    location: '长白山',
    album: '旅行'
  },
  {
    id: 8,
    title: '新年倒数',
    description: '在城市的最高点，一起迎接新年的到来，许下美好的愿望。',
    image: 'https://via.placeholder.com/400x300?text=Love+8',
    date: '2023.12.31',
    location: '城市观景台',
    album: '节日'
  },
  {
    id: 9,
    title: '一周年纪念',
    description: '不知不觉已经在一起一年了，我们的感情越来越深厚。',
    image: 'https://via.placeholder.com/400x300?text=Love+9',
    date: '2023.12.25',
    location: '街角咖啡馆',
    album: '约会'
  },
  {
    id: 10,
    title: '公园野餐',
    description: '阳光明媚的周末，我们在公园野餐，享受着美好的时光。',
    image: 'https://via.placeholder.com/400x300?text=Love+10',
    date: '2024.03.20',
    location: '城市公园',
    album: '日常'
  },
  {
    id: 11,
    title: '订婚仪式',
    description: '在亲朋好友的见证下，我们正式订婚，约定了美好的未来。',
    image: 'https://via.placeholder.com/400x300?text=Love+11',
    date: '2024.05.20',
    location: '海景餐厅',
    album: '节日'
  },
  {
    id: 12,
    title: '夏日泳池',
    description: '炎炎夏日，我们在泳池里玩耍，清凉又愉快。',
    image: 'https://via.placeholder.com/400x300?text=Love+12',
    date: '2024.07.15',
    location: '度假村',
    album: '旅行'
  }
]

// 过滤后的照片
const filteredPhotos = computed(() => {
  if (selectedAlbum.value === '全部') {
    return photos
  }
  return photos.filter(photo => photo.album === selectedAlbum.value)
})

// 打开照片模态框
const openPhotoModal = (photo: Photo) => {
  selectedPhoto.value = photo
  document.body.style.overflow = 'hidden'
}

// 关闭照片模态框
const closePhotoModal = () => {
  selectedPhoto.value = null
  document.body.style.overflow = 'auto'
}
</script>

<style scoped>
/* 页面基础样式 */
.gallery-page {
  background-color: #0f172a;
}

/* 照片卡片样式 */
.photo-card {
  position: relative !important;
  overflow: hidden !important;
  border-radius: 0.75rem !important;
  transition: all 0.3s ease !important;
}

.photo-card img {
  width: 100% !important;
  height: 256px !important;
  object-fit: cover !important;
  transition: transform 0.7s ease !important;
}

.photo-card:hover img {
  transform: scale(1.1) !important;
}

/* 照片卡片悬停效果 */
.photo-card .bg-gradient-to-t {
  opacity: 0 !important;
  transition: opacity 0.3s ease !important;
}

.photo-card:hover .bg-gradient-to-t {
  opacity: 1 !important;
}

/* 放大图标效果 */
.photo-card .absolute.inset-0.flex {
  opacity: 0 !important;
  transition: opacity 0.3s ease !important;
}

.photo-card:hover .absolute.inset-0.flex {
  opacity: 1 !important;
}

.photo-card .rounded-full {
  transform: scale(0.9) !important;
  transition: transform 0.3s ease !important;
}

.photo-card:hover .rounded-full {
  transform: scale(1) !important;
}

/* 模态框样式 */
.fixed.inset-0 {
  background-color: rgba(0, 0, 0, 0.9) !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  padding: 1rem !important;
  z-index: 50 !important;
}

.aspect-w-16 {
  position: relative !important;
  padding-bottom: 56.25% !important;
  width: 100% !important;
}

.aspect-h-9 {
  position: absolute !important;
  height: 100% !important;
  width: 100% !important;
  top: 0 !important;
  right: 0 !important;
  bottom: 0 !important;
  left: 0 !important;
}

.aspect-w-16 img {
  width: 100% !important;
  height: 100% !important;
  object-fit: contain !important;
}

/* 响应式样式 */
@media (max-width: 1024px) {
  .grid.grid-cols-1.sm\:grid-cols-2.lg\:grid-cols-3 {
    grid-template-columns: repeat(2, 1fr) !important;
  }
  
  .photo-card img {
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
  
  .photo-card img {
    height: 250px !important;
  }
  
  h2 {
    font-size: 2rem !important;
  }
  
  .text-2xl {
    font-size: 1.5rem !important;
  }
  
  .fixed.inset-0 {
    padding: 0.5rem !important;
  }
  
  .p-6 {
    padding: 1.25rem !important;
  }
}
</style>