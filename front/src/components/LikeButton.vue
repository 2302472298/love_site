<script setup lang="ts">
import { ref, onMounted, watch } from 'vue';
import { likeApi } from '../services/api';

// 组件属性
interface Props {
  contentId: number;
  contentType: 'story' | 'message';
  initialCount?: number;
  initialIsLiked?: boolean;
  size?: 'small' | 'medium' | 'large';
  variant?: 'default' | 'heart' | 'thumbs-up';
  disabled?: boolean;
}

const props = withDefaults(defineProps<Props>(), {
  initialCount: 0,
  initialIsLiked: false,
  size: 'medium',
  variant: 'heart',
  disabled: false
});

// 发出的事件
const emit = defineEmits<{
  'like-change': [isLiked: boolean, count: number];
}>();

// 组件状态
const isLiked = ref(props.initialIsLiked);
const count = ref(props.initialCount);
const loading = ref(false);

// 监听初始值变化
watch(() => props.initialIsLiked, (newVal) => {
  isLiked.value = newVal;
});

watch(() => props.initialCount, (newVal) => {
  count.value = newVal;
});

// 组件挂载时获取点赞状态
onMounted(async () => {
  // 只有当初始状态没有设置时才从API获取
  if (props.initialCount === 0 && !props.initialIsLiked) {
    await fetchLikeStatus();
  }
});

// 获取点赞状态
const fetchLikeStatus = async () => {
  try {
    const response = await likeApi.getStatus(props.contentType, props.contentId);
    if (response.data) {
      isLiked.value = response.data.isLiked;
      count.value = response.data.count || 0;
    }
  } catch (error) {
    console.error(`获取点赞状态失败 (${props.contentType}:${props.contentId}):`, error);
  }
};

// 切换点赞状态
const toggleLike = async () => {
  if (loading.value || props.disabled) return;
  
  loading.value = true;
  try {
    const response = await likeApi.toggleLike(props.contentType, props.contentId);
    
    // 更新本地状态
    isLiked.value = response.isLiked;
    count.value = response.count;
    
    // 发出事件通知父组件
    emit('like-change', isLiked.value, count.value);
  } catch (error) {
    console.error(`点赞操作失败 (${props.contentType}:${props.contentId}):`, error);
    // 操作失败时，恢复到之前的状态
    isLiked.value = !isLiked.value;
  } finally {
    loading.value = false;
  }
};

// 获取图标类
const getIconClass = () => {
  if (props.variant === 'thumbs-up') {
    return isLiked.value ? 'fa-thumbs-up text-primary' : 'fa-thumbs-up';
  }
  // 默认是心形
  return isLiked.value ? 'fa-heart text-red-400' : 'fa-heart';
};

// 获取按钮大小样式
const getSizeStyles = () => {
  switch (props.size) {
    case 'small':
      return {
        button: 'p-1',
        icon: 'text-sm',
        count: 'text-xs ml-1'
      };
    case 'large':
      return {
        button: 'px-4 py-2 rounded-full',
        icon: 'text-xl mr-1',
        count: 'text-base font-medium'
      };
    default: // medium
      return {
        button: 'px-3 py-1.5 rounded-full',
        icon: 'text-base mr-1',
        count: 'text-sm font-medium'
      };
  }
};

// 计算样式
const sizeStyles = getSizeStyles();
</script>

<template>
  <button 
    @click="toggleLike"
    :disabled="loading || disabled"
    class="flex items-center justify-center gap-1 transition-all duration-300 ease-in-out"
    :class="[
      sizeStyles.button,
      isLiked ? 'hover:bg-white/20' : 'hover:bg-white/10',
      loading ? 'opacity-70 cursor-not-allowed' : 'cursor-pointer',
      disabled ? 'opacity-50 cursor-not-allowed' : ''
    ]"
    :title="isLiked ? '取消点赞' : '点赞'"
  >
    <i 
      :class="['fas', getIconClass(), sizeStyles.icon]"
      :style="{
        transform: loading ? 'scale(0.9)' : 'scale(1)',
        transition: 'transform 0.2s ease'
      }"
    ></i>
    <span v-if="count !== undefined" :class="sizeStyles.count" class="text-white/80">
      {{ count }}
    </span>
  </button>
</template>

<style scoped>
/* 基础样式 */
button {
  background-color: transparent;
  color: white;
  border: none;
  outline: none;
  position: relative;
  overflow: hidden;
}

/* 点赞动画 */
@keyframes likeAnimation {
  0% { transform: scale(1); }
  50% { transform: scale(1.2); }
  100% { transform: scale(1); }
}

/* 点击效果 */
button:active:not(:disabled) {
  transform: scale(0.98);
}

/* 响应式调整 */
@media (max-width: 640px) {
  button {
    min-width: 32px;
    min-height: 32px;
  }
}
</style>