<template>
  <div class="editor-container">
    <div class="editor-card">
      <h2>写文章</h2>
      <form @submit.prevent="submitPost">
        <div class="form-group">
          <label>标题</label>
          <input v-model="title" type="text" placeholder="请输入文章标题" required />
        </div>
        <div class="form-group">
          <label>内容</label>
          <textarea v-model="content" rows="15" placeholder="在此输入文章内容..." required></textarea>
        </div>
        <div class="actions">
          <button type="button" @click="$router.back()" class="cancel-btn">取消</button>
          <button type="submit" class="submit-btn" :disabled="submitting">
            {{ submitting ? '发布中...' : '发布文章' }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue';
import axios from 'axios';
import { useRouter } from 'vue-router';

export default {
  name: 'BlogEditor',
  setup() {
    const title = ref('');
    const content = ref('');
    const submitting = ref(false);
    const router = useRouter();

    const submitPost = async () => {
      submitting.value = true;
      try {
        const token = localStorage.getItem('access_token');
        if (!token) {
          alert('请先登录');
          router.push('/login');
          return;
        }

        await axios.post('http://127.0.0.1:8000/posts', {
          title: title.value,
          content: content.value
        }, {
          headers: {
            'Authorization': `Bearer ${token}`
          }
        });

        alert('发布成功！');
        router.push('/');
      } catch (error) {
        console.error('发布失败:', error);
        alert('发布失败，请重试');
      } finally {
        submitting.value = false;
      }
    };

    return {
      title,
      content,
      submitting,
      submitPost
    };
  }
};
</script>

<style scoped>
.editor-container {
  max-width: 800px;
  margin: 2rem auto;
  padding: 0 1rem;
}

.editor-card {
  background: #fff;
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

h2 {
  margin-top: 0;
  color: #333;
  border-bottom: 1px solid #eee;
  padding-bottom: 1rem;
}

.form-group {
  margin-bottom: 1.5rem;
}

label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: bold;
  color: #555;
}

input, textarea {
  width: 100%;
  padding: 0.8rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 1rem;
  font-family: inherit;
  box-sizing: border-box;
}

input:focus, textarea:focus {
  border-color: #4caf50;
  outline: none;
}

.actions {
  display: flex;
  justify-content: flex-end;
  gap: 1rem;
}

button {
  padding: 0.8rem 1.5rem;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 1rem;
}

.cancel-btn {
  background: #f5f5f5;
  color: #666;
}

.submit-btn {
  background: #4caf50;
  color: white;
}

.submit-btn:disabled {
  background: #a5d6a7;
  cursor: not-allowed;
}
</style>