# 爱情纪念网站前端项目

这是一个基于Vue 3开发的浪漫爱情纪念网站，用于记录和展示情侣之间的美好时光。网站提供了多个功能模块，包括主页、故事时间线、记忆相册、重要日期倒计时等，让爱情故事得以永久保存和回忆。

## 功能特点

- **主页展示**：温馨的欢迎页面，展示情侣基本信息和重要倒计时
- **故事时间线**：记录恋爱过程中的重要里程碑和故事
- **记忆相册**：以网格布局展示美好瞬间的照片集
- **重要日期**：记录并倒计时重要纪念日（如相识纪念日、生日等）
- **爱的留言**：写下和保存爱的留言和祝福
- **响应式设计**：适配各种屏幕尺寸，在手机和电脑上都能完美展示
- **精美动画效果**：平滑的过渡动画和交互效果，提升用户体验

## 技术栈

- **前端框架**：Vue 3
- **TypeScript**：提供类型安全
- **Vite**：快速的开发构建工具
- **Vue Router**：路由管理
- **Tailwind CSS**：实用优先的CSS框架
- **Font Awesome**：图标库

## 项目结构

```
src/
├── assets/        # 静态资源
├── components/    # 可复用组件
├── router/        # 路由配置
├── services/      # API服务
├── views/         # 页面视图
├── App.vue        # 根组件
├── main.ts        # 入口文件
└── style.css      # 全局样式
```

## 安装与运行

### 前置要求

- Node.js 16+
- npm 或 yarn

### 安装依赖

```bash
npm install
# 或
yarn install
```

### 开发环境运行

```bash
npm run dev
# 或
yarn dev
```

### 构建生产版本

```bash
npm run build
# 或
yarn build
```

## 开发说明

1. 页面组件位于 `src/views/` 目录
2. 可复用组件位于 `src/components/` 目录
3. 路由配置在 `src/router/index.ts` 文件中
4. 全局样式在 `src/style.css` 文件中定义
5. 自定义Tailwind配置在 `tailwind.config.js` 文件中

## 注意事项

- 图片资源默认使用占位图，实际部署时请替换为真实图片
- 建议使用现代浏览器（Chrome、Firefox、Safari、Edge）访问
- 项目使用的第三方API可能需要配置相应的环境变量

## 许可证

MIT
