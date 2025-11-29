<script setup lang="ts">
import { ref, onMounted, computed } from 'vue';
import { likeApi } from '../services/api';

// 组件属性
interface Props {
  contentId: number;
  contentType: 'story' | 'message' | 'moment';
  title?: string;
  description?: string;
  shareUrl?: string;
  showCount?: boolean;
  size?: 'small' | 'medium' | 'large';
  position?: 'top' | 'bottom' | 'left' | 'right';
}

const props = withDefaults(defineProps<Props>(), {
  title: '分享我们的爱情故事',
  description: '查看我们的爱情故事，留下你的祝福',
  shareUrl: window.location.href,
  showCount: true,
  size: 'medium',
  position: 'bottom'
});

// 分享状态
const isOpen = ref(false);
const shareConfig = ref({
  shareLink: '',
  shareCount: 0
});
const loading = ref(false);

// 计算分享面板的位置样式
const panelPosition = computed(() => {
  const baseClasses = 'absolute z-50 opacity-0 invisible transition-all duration-300 transform scale-95';
  
  switch (props.position) {
    case 'top':
      return `${baseClasses} bottom-full mb-2 translate-y-2`;
    case 'left':
      return `${baseClasses} right-full mr-2 -translate-x-2`;
    case 'right':
      return `${baseClasses} left-full ml-2 translate-x-2`;
    default: // bottom
      return `${baseClasses} top-full mt-2 -translate-y-2`;
  }
});

// 打开分享面板时添加可见性类
const panelClasses = computed(() => {
  if (!isOpen.value) return panelPosition.value;
  
  const visibleClasses = 'opacity-100 visible scale-100';
  
  switch (props.position) {
    case 'top':
      return `${panelPosition.value} ${visibleClasses} translate-y-0`;
    case 'left':
      return `${panelPosition.value} ${visibleClasses} translate-x-0`;
    case 'right':
      return `${panelPosition.value} ${visibleClasses} translate-x-0`;
    default: // bottom
      return `${panelPosition.value} ${visibleClasses} translate-y-0`;
  }
});

// 获取分享按钮大小样式
const getButtonSize = () => {
  switch (props.size) {
    case 'small':
      return 'w-8 h-8';
    case 'large':
      return 'w-12 h-12';
    default: // medium
      return 'w-10 h-10';
  }
};

// 获取分享图标大小
const getIconSize = () => {
  switch (props.size) {
    case 'small':
      return 'text-sm';
    case 'large':
      return 'text-xl';
    default: // medium
      return 'text-base';
  }
};

const buttonSize = computed(() => getButtonSize());
const iconSize = computed(() => getIconSize());

// 组件挂载时获取分享配置
onMounted(() => {
  fetchShareConfig();
});

// 获取分享配置
const fetchShareConfig = async () => {
  try {
    const response = await likeApi.getShareConfig();
    if (response) {
      shareConfig.value = response;
    }
  } catch (error) {
    console.warn(`分享功能暂时不可用，使用默认配置`);
    // 设置默认值以避免页面错误
    shareConfig.value = {
      shareLink: props.shareUrl,
      shareCount: 0
    };
  }
};

// 生成分享链接
const generateShareLink = async () => {
  try {
    const response = await likeApi.generateShareLink(props.contentType, props.title, props.description, props.shareUrl);
    
    if (response && response.shareLink) {
      shareConfig.value.shareLink = response.shareLink;
      await copyToClipboard(response.shareLink);
    }
  } catch (error) {
    console.error(`生成分享链接失败:`, error);
  }
};

// 复制到剪贴板
const copyToClipboard = async (text: string) => {
  try {
    await navigator.clipboard.writeText(text);
    showToast('链接已复制到剪贴板');
  } catch (error) {
    console.error('复制失败:', error);
    showToast('复制失败，请手动复制链接');
  }
};

// 显示提示
const toast = ref({ show: false, message: '' });

const showToast = (message: string) => {
  toast.value = { show: true, message };
  setTimeout(() => {
    toast.value.show = false;
  }, 2000);
};

// 社交媒体分享
const shareToSocialMedia = async (platform: 'wechat' | 'weibo' | 'qq' | 'twitter' | 'facebook') => {
  // 生成分享链接
  if (!shareConfig.value.shareLink) {
    await generateShareLink();
  }
  
  const shareLink = encodeURIComponent(shareConfig.value.shareLink);
  const title = encodeURIComponent(props.title);
  const description = encodeURIComponent(props.description);
  
  let url = '';
  
  switch (platform) {
    case 'weibo':
      url = `https://service.weibo.com/share/share.php?url=${shareLink}&title=${title}&pic=&appkey=`;
      break;
    case 'qq':
      url = `https://connect.qq.com/widget/shareqq/index.html?url=${shareLink}&title=${title}&desc=${description}`;
      break;
    case 'twitter':
      url = `https://twitter.com/intent/tweet?url=${shareLink}&text=${title}`;
      break;
    case 'facebook':
      url = `https://www.facebook.com/sharer/sharer.php?u=${shareLink}`;
      break;
    case 'wechat':
      // 微信分享需要显示二维码，这里我们暂时使用复制链接的方式
      await copyToClipboard(shareConfig.value.shareLink);
      return;
  }
  
  // 打开新窗口分享
  window.open(url, '_blank', 'width=600,height=400');
};

// 关闭分享面板
const closePanel = () => {
  isOpen.value = false;
};

// 切换分享面板
const togglePanel = () => {
  isOpen.value = !isOpen.value;
};

// 点击外部关闭分享面板
const handleClickOutside = (event: MouseEvent) => {
  const target = event.target as HTMLElement;
  if (!target.closest('.share-button-container')) {
    closePanel();
  }
};

// 监听点击外部事件
onMounted(() => {
  document.addEventListener('click', handleClickOutside);
});
</script>

<template>
  <div class="share-button-container relative inline-block">
    <!-- 分享主按钮 -->
    <button 
      @click="togglePanel"
      :class="[buttonSize, 'flex items-center justify-center rounded-full bg-white/10 hover:bg-white/20 transition-all duration-300 ease-in-out relative']"
      :disabled="loading"
      title="分享到社交媒体"
    >
      <i :class="['fas fa-share-alt', iconSize]"></i>
      <!-- 分享计数 -->
      <span v-if="showCount && shareConfig.shareCount > 0" class="absolute -top-1 -right-1 bg-primary text-xs text-white rounded-full w-5 h-5 flex items-center justify-center">
        {{ shareConfig.shareCount }}
      </span>
    </button>
    
    <!-- 分享面板 -->
    <div 
      v-if="isOpen"
      :class="[panelClasses, 'bg-white/10 backdrop-blur-md p-3 rounded-lg shadow-lg border border-white/20 flex flex-col md:flex-row gap-2']"
    >
      <!-- 社交媒体图标按钮 -->
      <button 
        v-for="platform in ['wechat', 'weibo', 'qq', 'twitter', 'facebook']" 
        :key="platform"
        @click="shareToSocialMedia(platform as any)"
        :class="['w-10 h-10 flex items-center justify-center rounded-full transition-all duration-200 hover:scale-110', platformBg(platform)]"
        :title="platformTitle(platform)"
      >
        <i :class="['fab', getPlatformIcon(platform), 'text-white']"></i>
      </button>
      
      <!-- 复制链接按钮 -->
      <button 
        @click="generateShareLink"
        class="w-10 h-10 flex items-center justify-center rounded-full bg-white/15 hover:bg-white/25 transition-all duration-200 hover:scale-110"
        title="复制分享链接"
      >
        <i class="fas fa-link text-white"></i>
      </button>
    </div>
    
    <!-- 提示框 -->
    <div 
      v-if="toast.show"
      class="fixed top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 bg-black/70 text-white px-4 py-2 rounded-lg z-50 backdrop-blur-sm"
    >
      {{ toast.message }}
    </div>
  </div>
</template>

<script lang="ts">
// 获取平台图标
function getPlatformIcon(platform: string): string {
  const icons: Record<string, string> = {
    'wechat': 'fa-weixin',
    'weibo': 'fa-weibo',
    'qq': 'fa-qq',
    'twitter': 'fa-twitter',
    'facebook': 'fa-facebook-f'
  };
  return icons[platform] || 'fa-share-alt';
}

// 获取平台背景色
function platformBg(platform: string): string {
  const colors: Record<string, string> = {
    'wechat': 'bg-green-500',
    'weibo': 'bg-red-500',
    'qq': 'bg-blue-400',
    'twitter': 'bg-blue-400',
    'facebook': 'bg-blue-700'
  };
  return colors[platform] || 'bg-gray-500';
}

// 获取平台标题
function platformTitle(platform: string): string {
  const titles: Record<string, string> = {
    'wechat': '分享到微信',
    'weibo': '分享到微博',
    'qq': '分享到QQ',
    'twitter': '分享到Twitter',
    'facebook': '分享到Facebook'
  };
  return titles[platform] || '分享';
}
</script>

<style scoped>
/* 基础样式 */
button {
  border: none;
  outline: none;
  cursor: pointer;
  transition: transform 0.2s ease;
}

button:active {
  transform: scale(0.95);
}

/* 面板动画 */
@keyframes fadeIn {
  from { opacity: 0; transform: scale(0.95); }
  to { opacity: 1; transform: scale(1); }
}

@keyframes fadeOut {
  from { opacity: 1; transform: scale(1); }
  to { opacity: 0; transform: scale(0.95); }
}

/* 响应式调整 */
@media (max-width: 640px) {
  .share-button-container {
    --share-panel-width: 280px;
  }
  
  :deep(.share-panel) {
    max-width: calc(100vw - 20px);
    width: var(--share-panel-width);
    left: 50% !important;
    transform: translateX(-50%) !important;
  }
}
</style>