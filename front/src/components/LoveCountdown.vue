<template>
  <div class="love-countdown bg-gradient-to-r from-pink-500 to-rose-500 text-white rounded-xl p-6 shadow-lg mb-8">
    <h2 class="text-2xl font-bold mb-4 text-center">我们在一起的时光</h2>
    <div class="countdown-container grid grid-cols-4 gap-4">
      <div class="countdown-item bg-white/20 rounded-lg p-3 text-center backdrop-blur-sm">
        <div class="countdown-number text-3xl font-bold">{{ days }}</div>
        <div class="countdown-label text-sm">天</div>
      </div>
      <div class="countdown-item bg-white/20 rounded-lg p-3 text-center backdrop-blur-sm">
        <div class="countdown-number text-3xl font-bold">{{ hours }}</div>
        <div class="countdown-label text-sm">时</div>
      </div>
      <div class="countdown-item bg-white/20 rounded-lg p-3 text-center backdrop-blur-sm">
        <div class="countdown-number text-3xl font-bold">{{ minutes }}</div>
        <div class="countdown-label text-sm">分</div>
      </div>
      <div class="countdown-item bg-white/20 rounded-lg p-3 text-center backdrop-blur-sm">
        <div class="countdown-number text-3xl font-bold">{{ seconds }}</div>
        <div class="countdown-label text-sm">秒</div>
      </div>
    </div>
    <div class="anniversary-date text-center mt-4 text-sm opacity-90">
      纪念日: {{ anniversaryDate }}
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue';

// 定义纪念日日期（可以从props传入或从后端获取）
const startDate = ref(new Date('2023-01-01'));
const currentTime = ref(new Date());

// 计算纪念日格式化显示
const anniversaryDate = computed(() => {
  return startDate.value.toLocaleDateString('zh-CN', {
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  });
});

// 计算时间差
const timeDifference = computed(() => {
  const diff = currentTime.value.getTime() - startDate.value.getTime();
  const days = Math.floor(diff / (1000 * 60 * 60 * 24));
  const hours = Math.floor((diff % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
  const minutes = Math.floor((diff % (1000 * 60 * 60)) / (1000 * 60));
  const seconds = Math.floor((diff % (1000 * 60)) / 1000);
  
  return { days, hours, minutes, seconds };
});

const days = computed(() => timeDifference.value.days);
const hours = computed(() => String(timeDifference.value.hours).padStart(2, '0'));
const minutes = computed(() => String(timeDifference.value.minutes).padStart(2, '0'));
const seconds = computed(() => String(timeDifference.value.seconds).padStart(2, '0'));

// 定时器
let timer: number | null = null;

onMounted(() => {
  // 每秒更新一次时间
  timer = window.setInterval(() => {
    currentTime.value = new Date();
  }, 1000);
});

onUnmounted(() => {
  if (timer) {
    clearInterval(timer);
  }
});
</script>

<style scoped>
.love-countdown {
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.love-countdown:hover {
  transform: translateY(-5px);
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
}

.countdown-item {
  transition: transform 0.2s ease, background-color 0.2s ease;
}

.countdown-item:hover {
  transform: scale(1.05);
  background-color: rgba(255, 255, 255, 0.3);
}

.countdown-number {
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
}
</style>