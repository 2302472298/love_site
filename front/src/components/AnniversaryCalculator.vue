<template>
  <div class="anniversary-calculator bg-white rounded-xl shadow-lg p-6 mb-8">
    <h2 class="text-2xl font-bold mb-6 text-center text-gray-800">纪念日计算器</h2>
    
    <div class="mb-6">
      <label class="block text-gray-700 mb-2">选择纪念日类型</label>
      <select v-model="selectedAnniversary" class="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pink-500 focus:border-transparent transition-all">
        <option value="love">恋爱纪念日</option>
        <option value="wedding">结婚纪念日</option>
        <option value="first-meet">第一次见面</option>
        <option value="custom">自定义纪念日</option>
      </select>
    </div>
    
    <div class="mb-6" v-if="selectedAnniversary === 'custom'">
      <label class="block text-gray-700 mb-2">自定义纪念日名称</label>
      <input 
        v-model="customAnniversaryName" 
        type="text" 
        placeholder="请输入纪念日名称" 
        class="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pink-500 focus:border-transparent transition-all"
      />
    </div>
    
    <div class="mb-6">
      <label class="block text-gray-700 mb-2">选择日期</label>
      <input 
        v-model="anniversaryDate" 
        type="date" 
        class="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pink-500 focus:border-transparent transition-all"
      />
    </div>
    
    <button 
      @click="calculateAnniversary" 
      class="w-full bg-gradient-to-r from-pink-500 to-rose-500 text-white py-3 px-6 rounded-lg font-medium hover:from-pink-600 hover:to-rose-600 transition-all duration-300 shadow hover:shadow-lg transform hover:-translate-y-1"
    >
      计算纪念日
    </button>
    
    <!-- 结果显示 -->
    <div v-if="showResult" class="mt-8 bg-gray-50 p-5 rounded-lg border border-gray-100">
      <h3 class="text-xl font-semibold text-gray-800 mb-3">{{ displayAnniversaryName }}计算结果</h3>
      
      <div class="space-y-4">
        <div class="flex justify-between items-center pb-2 border-b border-gray-200">
          <span class="text-gray-600">已经在一起:</span>
          <span class="font-medium text-gray-900">{{ result.days }} 天</span>
        </div>
        
        <div class="flex justify-between items-center pb-2 border-b border-gray-200">
          <span class="text-gray-600">已经在一起:</span>
          <span class="font-medium text-gray-900">{{ result.months }} 个月 {{ result.daysInMonth }} 天</span>
        </div>
        
        <div class="flex justify-between items-center pb-2 border-b border-gray-200">
          <span class="text-gray-600">已经在一起:</span>
          <span class="font-medium text-gray-900">{{ result.years }} 年 {{ result.monthsInYear }} 个月</span>
        </div>
        
        <div class="flex justify-between items-center pb-2 border-b border-gray-200">
          <span class="text-gray-600">下个纪念日:</span>
          <span class="font-medium text-gray-900">{{ result.nextAnniversary }}</span>
        </div>
        
        <div class="flex justify-between items-center pb-2 border-b border-gray-200">
          <span class="text-gray-600">距离下个纪念日还有:</span>
          <span class="font-medium text-pink-600">{{ result.daysUntilNext }} 天</span>
        </div>
        
        <div class="flex justify-between items-center">
          <span class="text-gray-600">周年纪念:</span>
          <span class="font-medium text-gray-900">{{ result.anniversaryNumber }} 周年</span>
        </div>
      </div>
      
      <div v-if="result.isSpecialAnniversary" class="mt-4 p-3 bg-pink-50 border border-pink-200 rounded-lg text-center">
        <p class="text-pink-700 font-medium">🎉 特殊纪念日提醒 🎉</p>
        <p class="text-gray-700 mt-1">{{ result.specialAnniversaryMessage }}</p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue';

// 纪念日类型和自定义名称
const selectedAnniversary = ref('love');
const customAnniversaryName = ref('');

// 日期选择
const anniversaryDate = ref('2023-01-01');

// 结果显示控制
const showResult = ref(false);
const result = ref({
  days: 0,
  months: 0,
  daysInMonth: 0,
  years: 0,
  monthsInYear: 0,
  nextAnniversary: '',
  daysUntilNext: 0,
  anniversaryNumber: 0,
  isSpecialAnniversary: false,
  specialAnniversaryMessage: ''
});

// 显示的纪念日名称
const displayAnniversaryName = computed(() => {
  switch(selectedAnniversary.value) {
    case 'love': return '恋爱';
    case 'wedding': return '结婚';
    case 'first-meet': return '第一次见面';
    case 'custom': return customAnniversaryName.value || '自定义';
    default: return '纪念日';
  }
});

// 计算纪念日
const calculateAnniversary = () => {
  const start = new Date(anniversaryDate.value);
  const today = new Date();
  
  // 计算总天数
  const timeDiff = today.getTime() - start.getTime();
  const days = Math.floor(timeDiff / (1000 * 60 * 60 * 24));
  
  // 计算月份和剩余天数
  let months = 0;
  let tempDate = new Date(start);
  while (tempDate < today) {
    tempDate.setMonth(tempDate.getMonth() + 1);
    if (tempDate <= today) {
      months++;
    } else {
      tempDate.setMonth(tempDate.getMonth() - 1);
      break;
    }
  }
  const daysInMonth = Math.floor((today.getTime() - tempDate.getTime()) / (1000 * 60 * 60 * 24));
  
  // 计算年份和剩余月份
  const years = Math.floor(months / 12);
  const monthsInYear = months % 12;
  
  // 计算下个纪念日
  const nextAnniversary = new Date(today.getFullYear(), start.getMonth(), start.getDate());
  if (nextAnniversary < today) {
    nextAnniversary.setFullYear(nextAnniversary.getFullYear() + 1);
  }
  const daysUntilNext = Math.floor((nextAnniversary.getTime() - today.getTime()) / (1000 * 60 * 60 * 24));
  
  // 计算周年数
  const anniversaryNumber = nextAnniversary.getFullYear() - start.getFullYear();
  
  // 检查是否是特殊纪念日
  let isSpecialAnniversary = false;
  let specialAnniversaryMessage = '';
  
  if (daysUntilNext <= 30) {
    isSpecialAnniversary = true;
    specialAnniversaryMessage = `还有${daysUntilNext}天就是你们的${anniversaryNumber}周年纪念了！`;
    
    if (daysUntilNext === 0) {
      specialAnniversaryMessage = `今天是你们的${anniversaryNumber}周年纪念日！🎉`;
    }
  } else if (anniversaryNumber === 1) {
    isSpecialAnniversary = true;
    specialAnniversaryMessage = '一周年是纸婚，象征最初的结合如同纸张般纯洁！';
  } else if (anniversaryNumber === 5) {
    isSpecialAnniversary = true;
    specialAnniversaryMessage = '五周年是木婚，感情如木头般坚韧稳固！';
  } else if (anniversaryNumber === 10) {
    isSpecialAnniversary = true;
    specialAnniversaryMessage = '十周年是锡婚，象征婚姻如锡器般坚固不易破碎！';
  } else if (anniversaryNumber === 25) {
    isSpecialAnniversary = true;
    specialAnniversaryMessage = '二十五周年是银婚，感情如银器般珍贵永恒！';
  } else if (anniversaryNumber === 50) {
    isSpecialAnniversary = true;
    specialAnniversaryMessage = '五十周年是金婚，象征爱情如同金子般永恒不变！';
  }
  
  // 更新结果
  result.value = {
    days,
    months,
    daysInMonth,
    years,
    monthsInYear,
    nextAnniversary: nextAnniversary.toLocaleDateString('zh-CN', {
      year: 'numeric',
      month: 'long',
      day: 'numeric'
    }),
    daysUntilNext,
    anniversaryNumber,
    isSpecialAnniversary,
    specialAnniversaryMessage
  };
  
  showResult.value = true;
};
</script>

<style scoped>
.anniversary-calculator {
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.anniversary-calculator:hover {
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
}

button {
  position: relative;
  overflow: hidden;
}

button::after {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  width: 0;
  height: 0;
  border-radius: 50%;
  background-color: rgba(255, 255, 255, 0.3);
  transform: translate(-50%, -50%);
  transition: width 0.6s, height 0.6s;
}

button:active::after {
  width: 300px;
  height: 300px;
}

input, select {
  transition: border-color 0.3s, box-shadow 0.3s;
}

input:focus, select:focus {
  outline: none;
}

/* 动画效果 */
@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.mt-8 {
  animation: slideIn 0.5s ease-out;
}
</style>