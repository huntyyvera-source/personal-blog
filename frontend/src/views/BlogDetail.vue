<template>
  <div class="detail-container">
    <div v-if="loading" class="loading">加载中...</div>
    <div v-else-if="!post" class="error">文章不存在</div>
    
    <article v-else class="post-article">
      <header class="article-header">
        <h1 class="title">{{ post.title }}</h1>
        <div class="meta">
          <span>作者: {{ post.author_name || '未知' }}</span>
          <span>发布于: {{ formatDate(post.created_at) }}</span>
        </div>
      </header>
      
      <div class="content">
        {{ post.content }}
      </div>

      <div class="actions">
        <button @click="$router.back()" class="back-btn">返回列表</button>
        <button v-if="canDelete" @click="deletePost" class="delete-btn">删除文章</button>
      </div>
    </article>
  </div>
</template>

<script>
import { ref, onMounted, computed } from 'vue';
import axios from 'axios';
import { useRoute, useRouter } from 'vue-router';

export default {
  name: 'BlogDetail',
  setup() {
    const route = useRoute();
    const router = useRouter();
    const post = ref(null);
    const loading = ref(true);
    const currentUserId = ref(null);

    const fetchPost = async () => {
      try {
        const response = await axios.get(`http://127.0.0.1:8000/posts/${route.params.id}`);
        post.value = response.data;
        
        // 获取当前用户ID用于判断权限（简单做法，实际应从Token解析或API获取）
        // 这里我们假设登录时存了 user_id
        const storedId = localStorage.getItem('user_id');
        if (storedId) {
            currentUserId.value = parseInt(storedId);
        }
      } catch (error) {
        console.error('获取文章详情失败:', error);
      } finally {
        loading.value = false;
      }
    };

    const deletePost = async () => {
      if (!confirm('确定要删除这篇文章吗？')) return;
      
      try {
        const token = localStorage.getItem('access_token');
        await axios.delete(`http://127.0.0.1:8000/posts/${post.value.id}`, {
          headers: {
            'Authorization': `Bearer ${token}`
          }
        });
        alert('删除成功');
        router.push('/');
      } catch (error) {
        console.error('删除失败:', error);
        alert('删除失败，可能是权限不足');
      }
    };

    const canDelete = computed(() => {
      return post.value && currentUserId.value && post.value.author_id === currentUserId.value;
    });

    const formatDate = (dateString) => {
      const date = new Date(dateString);
      return date.toLocaleDateString() + ' ' + date.toLocaleTimeString();
    };

    onMounted(fetchPost);

    return {
      post,
      loading,
      canDelete,
      deletePost,
      formatDate
    };
  }
};
</script>

<style scoped>
.detail-container {
  max-width: 800px;
  margin: 2rem auto;
  padding: 0 1rem;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

.post-article {
  background: #fff;
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.05);
}

.article-header {
  border-bottom: 1px solid #eee;
  padding-bottom: 1rem;
  margin-bottom: 2rem;
}

.title {
  font-size: 2.5rem;
  color: #333;
  margin-bottom: 0.5rem;
}

.meta {
  color: #7f8c8d;
  font-size: 0.9rem;
}

.meta span {
  margin-right: 1.5rem;
}

.content {
  font-size: 1.1rem;
  line-height: 1.8;
  color: #2c3e50;
  white-space: pre-wrap; /* 保留换行 */
  min-height: 200px;
}

.actions {
  margin-top: 3rem;
  padding-top: 1rem;
  border-top: 1px solid #eee;
  display: flex;
  justify-content: space-between;
}

button {
  padding: 0.5rem 1rem;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 1rem;
}

.back-btn {
  background: #f5f5f5;
  color: #666;
}

.delete-btn {
  background: #ffebee;
  color: #f44336;
}

.loading, .error {
  text-align: center;
  margin-top: 3rem;
  font-size: 1.2rem;
  color: #7f8c8d;
}
</style>