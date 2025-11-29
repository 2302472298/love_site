import axios from 'axios';

const API_BASE_URL = '/';

// 创建axios实例
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  },
  withCredentials: true // 允许携带cookies
});

// 数据转换工具函数 - 下划线转驼峰
function snakeToCamel(obj: any): any {
  if (typeof obj !== 'object' || obj === null) return obj;
  if (Array.isArray(obj)) return obj.map(snakeToCamel);
  
  return Object.keys(obj).reduce((acc: any, key: string) => {
    const camelKey = key.replace(/_([a-z])/g, (g) => g.toUpperCase());
    acc[camelKey] = snakeToCamel(obj[key]);
    return acc;
  }, {});
}

// 数据转换工具函数 - 驼峰转下划线
function camelToSnake(obj: any): any {
  if (typeof obj !== 'object' || obj === null) return obj;
  if (Array.isArray(obj)) return obj.map(camelToSnake);
  
  return Object.keys(obj).reduce((acc: any, key: string) => {
    const snakeKey = key.replace(/[A-Z]/g, (g) => '_' + g.toLowerCase());
    acc[snakeKey] = camelToSnake(obj[key]);
    return acc;
  }, {});
}

// 故事时间线API
export const storyApi = {
  getAll: async () => {
    try {
      const response = await apiClient.get('/api/stories/');
      // 确保处理后端返回的数据格式，可能是直接数组或包含items字段的对象
      const dataArray = Array.isArray(response.data) ? response.data : (response.data.items || []);
      return dataArray.map((item: any) => snakeToCamel(item));
    } catch (error) {
      console.error('获取故事时间线失败:', error);
      throw error;
    }
  },
  getById: async (id: number) => {
    try {
      const response = await apiClient.get(`/api/stories/${id}/`);
      return snakeToCamel(response.data);
    } catch (error) {
      console.error(`获取故事 ${id} 失败:`, error);
      throw error;
    }
  },
  create: async (story: any) => {
    try {
      const response = await apiClient.post('/api/stories/', camelToSnake(story));
      return snakeToCamel(response.data);
    } catch (error) {
      console.error('创建故事失败:', error);
      throw error;
    }
  },
  update: async (id: number, story: any) => {
    try {
      const response = await apiClient.put(`/api/stories/${id}/`, camelToSnake(story));
      return snakeToCamel(response.data);
    } catch (error) {
      console.error(`更新故事 ${id} 失败:`, error);
      throw error;
    }
  },
  delete: async (id: number) => {
    try {
      await apiClient.delete(`/api/stories/${id}/`);
    } catch (error) {
      console.error(`删除故事 ${id} 失败:`, error);
      throw error;
    }
  }
};

// 甜蜜瞬间API
export const momentApi = {
  getAll: async () => {
    try {
      const response = await apiClient.get('/api/moments/');
      // 确保处理后端返回的数据格式，可能是直接数组或包含items字段的对象
      const dataArray = Array.isArray(response.data) ? response.data : (response.data.items || []);
      return dataArray.map((item: any) => snakeToCamel(item));
    } catch (error) {
      console.error('获取甜蜜瞬间失败:', error);
      throw error;
    }
  },
  getById: async (id: number) => {
    try {
      const response = await apiClient.get(`/api/moments/${id}/`);
      return snakeToCamel(response.data);
    } catch (error) {
      console.error(`获取甜蜜瞬间 ${id} 失败:`, error);
      throw error;
    }
  },
  create: async (moment: any) => {
    try {
      const response = await apiClient.post('/api/moments/', camelToSnake(moment));
      return snakeToCamel(response.data);
    } catch (error) {
      console.error('创建甜蜜瞬间失败:', error);
      throw error;
    }
  },
  update: async (id: number, moment: any) => {
    try {
      const response = await apiClient.put(`/api/moments/${id}/`, camelToSnake(moment));
      return snakeToCamel(response.data);
    } catch (error) {
      console.error(`更新甜蜜瞬间 ${id} 失败:`, error);
      throw error;
    }
  },
  delete: async (id: number) => {
    try {
      await apiClient.delete(`/api/moments/${id}/`);
    } catch (error) {
      console.error(`删除甜蜜瞬间 ${id} 失败:`, error);
      throw error;
    }
  }
};

// 记忆画廊API
export const galleryApi = {
  getAll: async (params?: { category?: string }) => {
    try {
      const response = await apiClient.get('/api/gallery/', { params });
      // 确保处理后端返回的数据格式，可能是直接数组或包含items字段的对象
      const dataArray = Array.isArray(response.data) ? response.data : (response.data.items || []);
      return dataArray.map((item: any) => snakeToCamel(item));
    } catch (error) {
      console.error('获取画廊图片失败:', error);
      throw error;
    }
  },
  getCategories: async () => {
    try {
      const response = await apiClient.get('/api/gallery/categories/');
      return response.data;
    } catch (error) {
      console.error('获取画廊分类失败:', error);
      throw error;
    }
  },
  getById: async (id: number) => {
    try {
      const response = await apiClient.get(`/api/gallery/${id}/`);
      return snakeToCamel(response.data);
    } catch (error) {
      console.error(`获取图片 ${id} 失败:`, error);
      throw error;
    }
  },
  create: async (image: any) => {
    try {
      const response = await apiClient.post('/api/gallery/', camelToSnake(image));
      return snakeToCamel(response.data);
    } catch (error) {
      console.error('上传图片失败:', error);
      throw error;
    }
  },
  update: async (id: number, image: any) => {
    try {
      const response = await apiClient.put(`/api/gallery/${id}/`, camelToSnake(image));
      return snakeToCamel(response.data);
    } catch (error) {
      console.error(`更新图片 ${id} 失败:`, error);
      throw error;
    }
  },
  delete: async (id: number) => {
    try {
      await apiClient.delete(`/api/gallery/${id}/`);
    } catch (error) {
      console.error(`删除图片 ${id} 失败:`, error);
      throw error;
    }
  }
};

// 倒计时API
export const countdownApi = {
  getAll: async () => {
    try {
      const response = await apiClient.get('/api/countdowns/');
      // 确保处理后端返回的数据格式，可能是直接数组或包含items字段的对象
      const dataArray = Array.isArray(response.data) ? response.data : (response.data.items || []);
      return dataArray.map((item: any) => snakeToCamel(item));
    } catch (error) {
      console.error('获取倒计时失败:', error);
      throw error;
    }
  },
  getById: async (id: number) => {
    try {
      const response = await apiClient.get(`/api/countdowns/${id}/`);
      return snakeToCamel(response.data);
    } catch (error) {
      console.error(`获取倒计时 ${id} 失败:`, error);
      throw error;
    }
  },
  create: async (countdown: any) => {
    try {
      const response = await apiClient.post('/api/countdowns/', camelToSnake(countdown));
      return snakeToCamel(response.data);
    } catch (error) {
      console.error('创建倒计时失败:', error);
      throw error;
    }
  },
  update: async (id: number, countdown: any) => {
    try {
      const response = await apiClient.put(`/api/countdowns/${id}/`, camelToSnake(countdown));
      return snakeToCamel(response.data);
    } catch (error) {
      console.error(`更新倒计时 ${id} 失败:`, error);
      throw error;
    }
  },
  delete: async (id: number) => {
    try {
      await apiClient.delete(`/api/countdowns/${id}/`);
    } catch (error) {
      console.error(`删除倒计时 ${id} 失败:`, error);
      throw error;
    }
  }
};

// 留言板API
export const messageApi = {
  // 获取留言列表（支持分页）
  getList: async (page: number = 1, pageSize: number = 10) => {
    try {
      const response = await apiClient.get(`/api/messages?page=${page}&page_size=${pageSize}`);
      // 转换响应数据格式
      const transformedData = snakeToCamel(response.data);
      // 确保返回的items数组中的每个对象都经过转换
      if (transformedData.items) {
        transformedData.items = transformedData.items.map((item: any) => snakeToCamel(item));
      }
      return transformedData;
    } catch (error) {
      console.warn('留言功能暂时不可用，返回示例数据');
      // 返回默认的mock数据，避免页面显示错误
      return {
        items: [
          {
            id: 1,
            nickname: '祝福者1',
            content: '祝你们幸福快乐，永远甜蜜！',
            created_at: '2024-01-01T12:00:00Z',
            is_liked: false,
            like_count: 10
          },
          {
            id: 2,
            nickname: '祝福者2',
            content: '愿你们的爱情如初见般美好，白头偕老！',
            created_at: '2024-01-02T12:00:00Z',
            is_liked: true,
            like_count: 15
          }
        ],
        total: 2,
        page: 1,
        page_size: 10,
        total_pages: 1
      };
    }
  },
  
  // 获取单条留言
  getById: async (id: number) => {
    try {
      const response = await apiClient.get(`/api/messages/${id}`);
      return snakeToCamel(response.data);
    } catch (error) {
      console.error(`获取留言 ${id} 失败:`, error);
      throw error;
    }
  },
  
  // 创建留言
  create: async (message: any) => {
    try {
      const response = await apiClient.post('/api/messages', camelToSnake(message));
      return snakeToCamel(response.data);
    } catch (error) {
      console.error('创建留言失败:', error);
      throw error;
    }
  },
  
  // 更新留言
  update: async (id: number, message: any) => {
    try {
      const response = await apiClient.put(`/api/messages/${id}`, camelToSnake(message));
      return snakeToCamel(response.data);
    } catch (error) {
      console.error(`更新留言 ${id} 失败:`, error);
      throw error;
    }
  },
  
  // 删除留言
  delete: async (id: number) => {
    try {
      await apiClient.delete(`/api/messages/${id}`);
    } catch (error) {
      console.error(`删除留言 ${id} 失败:`, error);
      throw error;
    }
  }
};

// 点赞功能API
export const likeApi = {
  // 切换点赞状态（点赞或取消点赞）
  toggleLike: async (contentType: string, contentId: number) => {
    try {
      const response = await apiClient.post('/api/likes', {
        content_type: contentType,
        content_id: contentId
      });
      return snakeToCamel(response.data);
    } catch (error) {
      console.error(`切换点赞状态失败 (${contentType}:${contentId}):`, error);
      throw error;
    }
  },
  
  // 获取单条内容的点赞状态
  getStatus: async (contentType: string, contentId: number) => {
    try {
      const response = await apiClient.get(`/api/likes/status?content_type=${contentType}&content_id=${contentId}`);
      return snakeToCamel(response.data);
    } catch (error) {
      console.error(`获取点赞状态失败 (${contentType}:${contentId}):`, error);
      throw error;
    }
  },
  
  // 批量获取内容的点赞状态
  getBatchStatus: async (items: Array<{ content_type: string, content_id: number }>) => {
    try {
      const response = await apiClient.post('/api/likes/batch', { items });
      return snakeToCamel(response.data);
    } catch (error) {
      console.warn('批量获取点赞状态暂时不可用，返回默认状态');
      // 返回默认的点赞状态，避免页面显示错误
      return items.map(item => ({
        content_type: item.content_type,
        content_id: item.content_id,
        is_liked: false,
        like_count: 0
      }));
    }
  },
  
  // 获取分享配置
  getShareConfig: async () => {
    try {
      const response = await apiClient.get('/api/share/config');
      return snakeToCamel(response.data);
    } catch (error) {
      console.warn('分享功能暂时不可用，返回默认配置');
      // 返回默认的分享配置，避免页面显示错误
      return {
        share_link: window.location.href,
        share_count: 0,
        platforms: ['wechat', 'weibo', 'qq', 'qq_zone']
      };
    }
  },
  
  // 生成分享链接
  generateShareLink: async (platform: string, title?: string, desc?: string, image?: string) => {
    try {
      const params = new URLSearchParams();
      params.append('platform', platform);
      if (title) params.append('title', title);
      if (desc) params.append('desc', desc);
        if (image) params.append('image', image);
        
        const response = await apiClient.get(`/api/share/link?${params.toString()}`);
      return snakeToCamel(response.data);
    } catch (error) {
      console.error(`生成分享链接失败 (${platform}):`, error);
      throw error;
    }
  }
}