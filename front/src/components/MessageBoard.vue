<script setup lang="ts">
import { ref, onMounted, reactive } from 'vue';
import { messageApi, likeApi } from '../services/api';
import ScrollAnimation from './ScrollAnimation.vue';

// 留言数据类型定义
interface Message {
  id: number;
  nickname: string;
  content: string;
  email: string;
  likeCount: number;
  isLiked: boolean;
  createdAt: string;
  updatedAt: string;
}

// 留言列表数据
const messages = ref<Message[]>([]);
const loading = ref(false);
const error = ref('');
const success = ref('');
const currentPage = ref(1);
const totalPages = ref(1);
const pageSize = 10;

// 表单数据
const formData = reactive({
  nickname: '',
  email: '',
  content: ''
});

// 编辑状态
const editingMessage = ref<Message | null>(null);
const isEditing = ref(false);

// 获取留言列表
const fetchMessages = async (page: number = 1) => {
  loading.value = true;
  error.value = '';
  try {
    const response = await messageApi.getList(page, pageSize);
    messages.value = response.items || [];
    currentPage.value = response.currentPage || 1;
    totalPages.value = response.totalPages || 1;
    
    // 批量获取点赞状态
    if (messages.value.length > 0) {
      await fetchLikeStatuses();
    }
  } catch (err) {
    console.warn('留言功能暂时不可用，显示示例留言');
    // 使用mock数据避免页面空白
    messages.value = [
      {
        id: 1,
        nickname: '祝福者',
        content: '祝你们幸福美满，永浴爱河！',
        email: '',
        likeCount: 5,
        isLiked: false,
        createdAt: new Date().toISOString(),
        updatedAt: new Date().toISOString()
      },
      {
        id: 2,
        nickname: '友人',
        content: '愿你们的爱情如星辰般永恒，如海洋般深邃。',
        email: '',
        likeCount: 3,
        isLiked: false,
        createdAt: new Date().toISOString(),
        updatedAt: new Date().toISOString()
      }
    ];
    currentPage.value = 1;
    totalPages.value = 1;
  } finally {
    loading.value = false;
  }
};

// 批量获取点赞状态
const fetchLikeStatuses = async () => {
  try {
    const items = messages.value.map(msg => ({
      content_type: 'message',
      content_id: msg.id
    }));
    
    if (items.length > 0) {
      const response = await likeApi.getBatchStatus(items);
      
      // 更新每个留言的点赞状态
      messages.value.forEach(msg => {
        const key = `message_${msg.id}`;
        if (response.status && response.status[key]) {
          msg.isLiked = response.status[key].isLiked;
          msg.likeCount = response.status[key].count || 0;
        }
      });
    }
  } catch (err) {
    console.warn('获取点赞状态暂时不可用，保持默认状态');
  }
};

// 提交留言
const submitMessage = async () => {
  // 表单验证
  if (!formData.nickname.trim() || !formData.content.trim()) {
    error.value = '昵称和内容不能为空';
    return;
  }
  
  // 邮箱格式验证
  if (formData.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formData.email)) {
    error.value = '请输入有效的邮箱地址';
    return;
  }
  
  loading.value = true;
  error.value = '';
  success.value = '';
  
  try {
    if (isEditing.value && editingMessage.value) {
      // 更新留言
      await messageApi.update(editingMessage.value.id, {
        nickname: formData.nickname,
        email: formData.email,
        content: formData.content
      });
      success.value = '留言更新成功';
      resetForm();
    } else {
      // 创建新留言
      await messageApi.create({
        nickname: formData.nickname,
        email: formData.email,
        content: formData.content
      });
      success.value = '留言发表成功';
      resetForm();
    }
    
    // 重新获取留言列表
    fetchMessages(1);
  } catch (err) {
    error.value = isEditing.value ? '更新留言失败' : '发表留言失败';
    console.error(error.value, err);
  } finally {
    loading.value = false;
  }
};

// 重置表单
const resetForm = () => {
  formData.nickname = '';
  formData.email = '';
  formData.content = '';
  isEditing.value = false;
  editingMessage.value = null;
};

// 编辑留言
const editMessage = (message: Message) => {
  editingMessage.value = message;
  formData.nickname = message.nickname;
  formData.email = message.email || '';
  formData.content = message.content;
  isEditing.value = true;
  
  // 滚动到表单顶部
  const formElement = document.getElementById('message-form');
  if (formElement) {
    formElement.scrollIntoView({ behavior: 'smooth' });
  }
};

// 删除留言
const deleteMessage = async (id: number) => {
  if (!confirm('确定要删除这条留言吗？')) return;
  
  try {
    await messageApi.delete(id);
    success.value = '留言删除成功';
    
    // 重新获取留言列表
    fetchMessages(currentPage.value);
  } catch (err) {
    error.value = '删除留言失败';
    console.error('删除留言失败:', err);
  }
};

// 切换点赞状态
const toggleLike = async (message: Message) => {
  try {
    const response = await likeApi.toggleLike('message', message.id);
    message.isLiked = response.isLiked;
    message.likeCount = response.count;
  } catch (err) {
    console.error('点赞操作失败:', err);
  }
};

// 页码处理
const goToPage = (page: number) => {
  if (page > 0 && page <= totalPages.value && page !== currentPage.value) {
    fetchMessages(page);
  }
};

// 组件挂载时获取数据
onMounted(() => {
  fetchMessages();
});
</script>

<template>
  <div class="max-w-4xl mx-auto px-4 py-8">
    <!-- 留言板标题 -->
    <ScrollAnimation animation="fade-up">
      <h2 class="font-orbitron font-bold text-3xl md:text-4xl text-white text-center mb-16 text-shadow">
        爱的<span class="text-primary">留言板</span>
      </h2>
    </ScrollAnimation>
    
    <!-- 消息提示 -->
    <div v-if="success" class="mb-4 p-4 bg-green-500/20 border border-green-500/30 rounded-lg text-green-300 animate-fade-in">
      {{ success }}
    </div>
    <div v-if="error" class="mb-4 p-4 bg-red-500/20 border border-red-500/30 rounded-lg text-red-300 animate-fade-in">
      {{ error }}
    </div>
    
    <!-- 留言表单 -->
    <ScrollAnimation animation="fade-up" :delay="200">
      <div id="message-form" class="bg-white/5 backdrop-blur-md rounded-2xl p-6 mb-12 border border-white/10 shadow-lg card-hover">
        <h3 class="font-orbitron text-xl text-white mb-4">
          {{ isEditing ? '编辑留言' : '写下你的祝福' }}
        </h3>
        
        <div class="space-y-4">
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label for="nickname" class="block text-sm font-medium text-white/80 mb-1">昵称 <span class="text-red-400">*</span></label>
              <input 
                type="text" 
                id="nickname"
                v-model="formData.nickname"
                class="w-full px-4 py-2 bg-white/10 border border-white/20 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent transition-all"
                placeholder="请输入您的昵称"
              />
            </div>
            <div>
              <label for="email" class="block text-sm font-medium text-white/80 mb-1">邮箱 (选填)</label>
              <input 
                type="email" 
                id="email"
                v-model="formData.email"
                class="w-full px-4 py-2 bg-white/10 border border-white/20 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent transition-all"
                placeholder="请输入您的邮箱"
              />
            </div>
          </div>
          
          <div>
            <label for="content" class="block text-sm font-medium text-white/80 mb-1">留言内容 <span class="text-red-400">*</span></label>
            <textarea 
              id="content"
              v-model="formData.content"
              rows="4"
              class="w-full px-4 py-2 bg-white/10 border border-white/20 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent transition-all resize-none"
              placeholder="写下您对这对恋人的祝福或想说的话..."
            ></textarea>
          </div>
          
          <div class="flex flex-col sm:flex-row justify-between items-center gap-4">
            <div v-if="isEditing" class="text-white/60 text-sm">
              上次编辑于: {{ editingMessage?.updatedAt || '' }}
            </div>
            
            <div class="flex gap-3">
              <button 
                v-if="isEditing" 
                @click="resetForm"
                class="btn-secondary px-5 py-2 rounded-full text-white font-medium transition-all duration-300 transform hover:scale-105"
              >
                取消
              </button>
              <button 
                @click="submitMessage"
                :disabled="loading"
                class="btn-primary px-5 py-2 rounded-full text-white font-medium transition-all duration-300 transform hover:scale-105 disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {{ loading ? '提交中...' : (isEditing ? '更新留言' : '发表留言') }}
              </button>
            </div>
          </div>
        </div>
      </div>
    </ScrollAnimation>
    
    <!-- 留言列表 -->
    <ScrollAnimation animation="fade-up" :delay="400">
      <h3 class="font-orbitron text-2xl text-white mb-6">大家的祝福 ({{ messages.length }} 条)</h3>
      
      <div v-if="loading && messages.length === 0" class="flex justify-center items-center py-16">
        <div class="animate-pulse text-white/60">加载中...</div>
      </div>
      
      <div v-else-if="messages.length === 0" class="text-center py-16 text-white/60">
        <p>暂无留言，快来发表第一条留言吧！</p>
      </div>
      
      <div v-else class="space-y-6">
        <div 
          v-for="message in messages" 
          :key="message.id"
          class="bg-white/5 backdrop-blur-md rounded-2xl p-6 border border-white/10 shadow-lg card-hover"
        >
          <div class="flex justify-between items-start mb-2">
            <div class="flex items-center gap-3">
              <div class="w-10 h-10 rounded-full bg-primary/30 flex items-center justify-center text-primary font-bold text-lg">
                {{ message.nickname.charAt(0).toUpperCase() }}
              </div>
              <div>
                <h4 class="font-medium text-white">{{ message.nickname }}</h4>
                <p class="text-xs text-white/50">{{ new Date(message.createdAt).toLocaleString() }}</p>
              </div>
            </div>
            
            <div class="flex gap-2">
              <button 
                @click="toggleLike(message)"
                class="flex items-center gap-1 px-3 py-1 rounded-full transition-all duration-300 hover:bg-white/10 text-white/70 hover:text-white"
              >
                <i :class="['fas', message.isLiked ? 'fa-heart text-red-400' : 'fa-heart']"></i>
                <span>{{ message.likeCount }}</span>
              </button>
              
              <!-- 编辑和删除按钮只在有email且匹配时显示 -->
              <template v-if="message.email && formData.email && message.email === formData.email">
                <button 
                  @click="editMessage(message)"
                  class="p-1 rounded-full transition-all duration-300 hover:bg-white/10 text-white/70 hover:text-white"
                  title="编辑"
                >
                  <i class="fas fa-edit"></i>
                </button>
                <button 
                  @click="deleteMessage(message.id)"
                  class="p-1 rounded-full transition-all duration-300 hover:bg-white/10 text-white/70 hover:text-white"
                  title="删除"
                >
                  <i class="fas fa-trash-alt"></i>
                </button>
              </template>
            </div>
          </div>
          
          <div class="mt-4 text-white/80 leading-relaxed">
            {{ message.content }}
          </div>
        </div>
      </div>
      
      <!-- 分页 -->
      <div v-if="totalPages > 1" class="flex justify-center mt-10">
        <nav class="inline-flex rounded-md shadow">
          <button
            @click="goToPage(currentPage - 1)"
            :disabled="currentPage === 1"
            class="px-4 py-2 text-sm font-medium text-white/70 bg-white/5 hover:bg-white/10 rounded-l-md disabled:opacity-50 disabled:cursor-not-allowed transition-all"
          >
            <i class="fas fa-chevron-left"></i>
          </button>
          
          <button
            v-for="page in Math.min(totalPages, 5)"
            :key="page"
            @click="goToPage(page)"
            class="px-4 py-2 text-sm font-medium transition-all"
            :class="currentPage === page ? 'bg-primary text-white' : 'text-white/70 bg-white/5 hover:bg-white/10'"
          >
            {{ page }}
          </button>
          
          <button
            v-if="totalPages > 5"
            @click="goToPage(6)"
            class="px-4 py-2 text-sm font-medium text-white/70 bg-white/5 hover:bg-white/10 transition-all"
          >
            ...
          </button>
          
          <button
            v-if="totalPages > 5"
            @click="goToPage(totalPages)"
            class="px-4 py-2 text-sm font-medium text-white/70 bg-white/5 hover:bg-white/10 transition-all"
          >
            {{ totalPages }}
          </button>
          
          <button
            @click="goToPage(currentPage + 1)"
            :disabled="currentPage === totalPages"
            class="px-4 py-2 text-sm font-medium text-white/70 bg-white/5 hover:bg-white/10 rounded-r-md disabled:opacity-50 disabled:cursor-not-allowed transition-all"
          >
            <i class="fas fa-chevron-right"></i>
          </button>
        </nav>
      </div>
    </ScrollAnimation>
  </div>
</template>

<style scoped>
/* 自定义样式 */
.btn-primary {
  background-color: #ff007f;
  border: none;
  position: relative;
  overflow: hidden;
  font-family: 'Orbitron', sans-serif;
}

.btn-primary:hover {
  background-color: #cc0066;
  box-shadow: 0 10px 25px rgba(255, 0, 127, 0.3);
}

.btn-secondary {
  background-color: transparent;
  border: 1px solid rgba(255, 255, 255, 0.5);
  font-family: 'Orbitron', sans-serif;
}

.btn-secondary:hover {
  border-color: rgba(255, 0, 127, 0.8);
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.3);
}

/* 响应式调整 */
@media (max-width: 640px) {
  .card-hover {
    transform: none;
  }
}
</style>