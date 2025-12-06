import { createRouter, createWebHistory } from 'vue-router'
import BlogHome from '../views/BlogHome.vue'
import LoginPage from '../views/Login.vue'
import RegisterPage from '../views/Register.vue'
import BlogEditor from '../views/BlogEditor.vue'
import BlogDetail from '../views/BlogDetail.vue'

const routes = [
  { path: '/', name: 'Home', component: BlogHome },
  { path: '/login', name: 'Login', component: LoginPage },
  { path: '/register', name: 'Register', component: RegisterPage },
  { path: '/post/new', name: 'CreatePost', component: BlogEditor },
  { path: '/post/:id', name: 'PostDetail', component: BlogDetail },
  { path: '/profile', name: 'Profile', component: () => import('../views/Profile.vue') },
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
})

export default router
