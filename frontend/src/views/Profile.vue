<template>
  <div class="profile-page">
    <div class="profile-card">
      <h1>个人信息</h1>
      <p>这里是个人信息页占位：待实现获取 /me 并显示用户信息。</p>
      <button @click="$router.push('/')" style="margin-right: 10px; background: #2196f3;">返回首页</button>
      <button @click="logout">退出登录</button>
    </div>
  </div>
</template>

<script>
export default {
  name: 'ProfilePage',
  methods: {
    logout() {
      try {
        localStorage.removeItem('access_token')
        window.location.href = '/login'
      } catch (e) {
        console.error(e)
      }
    }
  }
}
</script>

<style scoped>
.profile-page{
  display:flex;
  justify-content:center;
  align-items:center;
  height:100vh;
  background: linear-gradient(135deg, #1a1a1a, #2b2b2b);
  color:#fff;
}
.profile-card{
  background: rgba(255,255,255,0.06);
  padding:2rem;
  border-radius:12px;
  max-width:600px;
  width:90%;
  text-align:center;
}
.profile-card button{
  margin-top:1rem;
  padding:0.6rem 1rem;
  border:none;
  border-radius:6px;
  background:#e74c3c;
  color:#fff;
  cursor:pointer;
}
</style>
