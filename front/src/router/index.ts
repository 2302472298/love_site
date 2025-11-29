import { createRouter, createWebHistory, type RouteRecordRaw } from 'vue-router';
import HomePage from '../views/HomePage.vue';
import StoryPage from '../views/StoryPage.vue';
import MomentsPage from '../views/MomentsPage.vue';
import DatesPage from '../views/DatesPage.vue';
import MessagesPage from '../views/MessagesPage.vue';
import GalleryPage from '../views/GalleryPage.vue';

const routes: Array<RouteRecordRaw> = [
  {
    path: '/',
    name: 'Home',
    component: HomePage,
    meta: { title: '我们的爱情故事' }
  },
  {
    path: '/story',
    name: 'Story',
    component: StoryPage,
    meta: { title: '相遇故事' }
  },
  {
    path: '/moments',
    name: 'Moments',
    component: MomentsPage,
    meta: { title: '甜蜜瞬间' }
  },
  {
    path: '/dates',
    name: 'Dates',
    component: DatesPage,
    meta: { title: '重要日期' }
  },
  {
    path: '/messages',
    name: 'Messages',
    component: MessagesPage,
    meta: { title: '爱的留言' }
  },
  {
    path: '/gallery',
    name: 'Gallery',
    component: GalleryPage,
    meta: { title: '记忆画廊' }
  },
  // 404 路由
  {
    path: '/:pathMatch(.*)*',
    redirect: '/'
  }
];

const router = createRouter({
  history: createWebHistory(),
  routes
});

// 路由前置守卫，设置页面标题
router.beforeEach((to, _from, next) => {
  // 设置页面标题
  document.title = to.meta.title as string || '我们的爱情故事';
  next();
});

export default router;
