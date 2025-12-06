<template>
  <div class="blog-container">
    <header class="blog-header">
      <h1>我的个人博客</h1>
      <div class="actions">
        <button v-if="isLoggedIn" @click="$router.push('/post/new')" class="create-btn">写文章</button>
        <button v-if="!isLoggedIn" @click="$router.push('/login')" class="login-btn">登录</button>
        <button v-if="isLoggedIn" @click="logout" class="logout-btn">退出</button>
      </div>
    </header>

    <div class="post-list">
      <div v-if="loading" class="loading">加载中...</div>
      <div v-else-if="posts.length === 0" class="empty">暂无文章</div>
      
      <div v-else v-for="post in posts" :key="post.id" class="post-card" @click="$router.push(`/post/${post.id}`)">
        <h2 class="post-title">{{ post.title }}</h2>
        <p class="post-meta">
          作者: {{ post.author_name || '未知' }} | 
          时间: {{ formatDate(post.created_at) }}
        </p>
        <p class="post-summary">{{ post.summary }}</p>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue';
import axios from 'axios';
import { useRouter } from 'vue-router';

export default {
  name: 'BlogHome',
  setup() {
    const posts = ref([]);
    const loading = ref(true);
    const isLoggedIn = ref(!!localStorage.getItem('access_token'));
    const router = useRouter();

    const fetchPosts = async () => {
      try {
        const response = await axios.get('http://127.0.0.1:8000/posts');
        posts.value = response.data;
      } catch (error) {
        console.error('获取文章失败:', error);
      } finally {
        loading.value = false;
      }
    };

    const logout = () => {
      localStorage.removeItem('access_token');
      localStorage.removeItem('username');
      isLoggedIn.value = false;
      router.push('/login');
    };

    const formatDate = (dateString) => {
      const date = new Date(dateString);
      return date.toLocaleDateString() + ' ' + date.toLocaleTimeString();
    };

    onMounted(fetchPosts);

    return {
      posts,
      loading,
      isLoggedIn,
      logout,
      formatDate
    };
  }
};
</script>

<style scoped>
.blog-container {
  max-width: 800px;
  margin: 0 auto;
  padding: 2rem;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

.blog-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 3rem;
  border-bottom: 2px solid #eee;
  padding-bottom: 1rem;
}

.blog-header h1 {
  font-size: 2.5rem;
  color: #333;
  margin: 0;
}

.actions button {
  margin-left: 1rem;
  padding: 0.5rem 1rem;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 1rem;
  transition: background 0.3s;
}

.create-btn {
  background-color: #4caf50;
  color: white;
}

.login-btn {
  background-color: #2196f3;
  color: white;
}

.logout-btn {
  background-color: #f44336;
  color: white;
}

.post-card {
  background: #fff;
  border-radius: 8px;
  padding: 1.5rem;
  margin-bottom: 1.5rem;
  box-shadow: 0 2px 5px rgba(0,0,0,0.05);
  cursor: pointer;
  transition: transform 0.2s, box-shadow 0.2s;
  border: 1px solid #eee;
}

.post-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 5px 15px rgba(0,0,0,0.1);
}

.post-title {
  margin-top: 0;
  color: #2c3e50;
  font-size: 1.5rem;
}

.post-meta {
  color: #7f8c8d;
  font-size: 0.9rem;
  margin-bottom: 1rem;
}

.post-summary {
  color: #34495e;
  line-height: 1.6;
}

.loading, .empty {
  text-align: center;
  color: #7f8c8d;
  font-size: 1.2rem;
  margin-top: 3rem;
}
</style>