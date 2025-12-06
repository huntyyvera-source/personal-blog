<template>
  <div class="login-container">
    <div class="login-card">
      <h1 class="title">登录</h1>
      <form @submit.prevent="handleLogin">
        <div class="form-group">
          <label for="username">用户名</label>
          <input
            id="username"
            v-model="username"
            type="text"
            placeholder="请输入用户名"
            required
          />
        </div>
        <div class="form-group">
          <label for="password">密码</label>
          <input
            id="password"
            v-model="password"
            type="password"
            placeholder="请输入密码"
            required
          />
        </div>
        <div class="form-group remember-me">
          <input
            id="rememberMe"
            v-model="rememberMe"
            type="checkbox"
          />
          <label for="rememberMe">记住我</label>
        </div>
        <button type="submit" class="submit-button" :disabled="loading">
          {{ loading ? "登录中..." : "登录" }}
        </button>
      </form>
      <p v-if="errorMessage" class="error-message">{{ errorMessage }}</p>
      
      <div class="register-link">
        还没有账号？<router-link to="/register">立即注册</router-link>
      </div>
    </div>
  </div>
</template>

<script>
import { ref } from "vue";
import axios from "axios";

export default {
  name: "LoginPage",
  setup() {
    const username = ref(localStorage.getItem("saved_username") || "");
    const password = ref("");
    const rememberMe = ref(false);
    const loading = ref(false);
    const errorMessage = ref("");

    const handleLogin = async () => {
      if (!username.value || !password.value) {
        errorMessage.value = "用户名和密码不能为空";
        return;
      }

      loading.value = true;
      errorMessage.value = "";

      try {
        const response = await axios.post("http://127.0.0.1:8000/login", {
          username: username.value,
          password: password.value,
        });

        const { access_token, user_id, username: returnedUsername } = response.data;
        localStorage.setItem("access_token", access_token);
        localStorage.setItem("user_id", user_id);
        localStorage.setItem("username", returnedUsername);

        if (rememberMe.value) {
          localStorage.setItem("saved_username", username.value);
        } else {
          localStorage.removeItem("saved_username");
        }

        // 跳转到首页
        window.location.href = "/";
      } catch (error) {
        console.error("登录错误:", error);
        errorMessage.value = "登录失败，请检查用户名和密码";
      } finally {
        loading.value = false;
      }
    };

    return {
      username,
      password,
      rememberMe,
      loading,
      errorMessage,
      handleLogin,
    };
  },
};
</script>

<style scoped>
/* 登录页面样式 */
.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
  background: linear-gradient(to bottom right, #1a1a1a, #333);
}

.login-card {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border-radius: 15px;
  padding: 2rem;
  width: 100%;
  max-width: 400px;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.3);
  color: #fff;
}

.title {
  text-align: center;
  font-size: 1.5rem;
  margin-bottom: 1rem;
}

.form-group {
  margin-bottom: 1rem;
}

label {
  display: block;
  margin-bottom: 0.5rem;
  font-size: 0.9rem;
}

input {
  width: 100%;
  padding: 0.5rem;
  border: none;
  border-radius: 5px;
  background: rgba(255, 255, 255, 0.2);
  color: #fff;
}

input::placeholder {
  color: rgba(255, 255, 255, 0.5);
}

.submit-button {
  width: 100%;
  padding: 0.7rem;
  border: none;
  border-radius: 5px;
  background: #4caf50;
  color: #fff;
  font-size: 1rem;
  cursor: pointer;
  transition: background 0.3s;
}

.submit-button:disabled {
  background: #888;
  cursor: not-allowed;
}

.submit-button:hover:not(:disabled) {
  background: #45a049;
}

.error-message {
  color: #ff4d4d;
  text-align: center;
  margin-top: 1rem;
}

.remember-me {
  display: flex;
  align-items: center;
  margin-bottom: 1rem;
}

.remember-me input {
  width: auto;
  margin-right: 0.5rem;
}

.register-link {
  text-align: center;
  margin-top: 1rem;
  font-size: 0.9rem;
}

.register-link a {
  color: #4caf50;
  text-decoration: none;
}

.register-link a:hover {
  text-decoration: underline;
}
</style>