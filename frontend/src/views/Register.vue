<template>
  <div class="register-container">
    <div class="register-card">
      <h1 class="title">注册</h1>
      <form @submit.prevent="handleRegister">
        <div class="form-group">
          <label for="username">用户名</label>
          <input id="username" v-model="username" type="text" placeholder="请输入用户名" required />
        </div>
        <div class="form-group">
          <label for="password">密码</label>
          <input id="password" v-model="password" type="password" placeholder="请输入密码" required />
        </div>
        <button type="submit" class="submit-button" :disabled="loading">{{ loading ? '注册中...' : '注册' }}</button>
      </form>
      <p v-if="message" class="info">{{ message }}</p>
      <p class="to-login">已有账号？ <router-link to="/login">去登录</router-link></p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const username = ref('')
const password = ref('')
const loading = ref(false)
const message = ref('')

const handleRegister = async () => {
  if (!username.value || !password.value) {
    message.value = '用户名和密码不能为空'
    return
  }
  loading.value = true
  message.value = ''
  try {
    const resp = await axios.post('http://127.0.0.1:8000/register', {
      username: username.value,
      password: password.value,
    })
    if (resp.status === 200 || resp.status === 201) {
      message.value = '注册成功，正在跳转到登录页...'
      setTimeout(() => {
        window.location.href = '/login'
      }, 800)
    }
  } catch (err) {
    console.error(err)
    if (err.response && err.response.data && err.response.data.detail) {
      message.value = err.response.data.detail
    } else {
      message.value = '注册失败，请稍后重试'
    }
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.register-container{display:flex;align-items:center;justify-content:center;height:100vh;background:linear-gradient(135deg,#1a1a1a,#333);}
.register-card{background:rgba(255,255,255,0.06);padding:2rem;border-radius:12px;color:#fff;max-width:420px;width:90%;}
.form-group{margin-bottom:1rem}
label{display:block;margin-bottom:.5rem}
input{width:100%;padding:.5rem;border-radius:6px;border:none;background:rgba(255,255,255,0.12);color:#fff}
.submit-button{width:100%;padding:.6rem;border-radius:6px;border:none;background:#4caf50;color:#fff;cursor:pointer}
.info{margin-top:1rem;color:#bfe3bf}
.to-login{margin-top:.6rem}
</style>
