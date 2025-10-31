# 个人信息展示与管理系统 — 项目交付与续接说明（自包含）

说明：保存此文件后，任何新开聊天把本文件内容粘贴给我，我能立刻接上进度并继续提供代码或修复建议。请保持此文件放在项目根目录：`c:\Users\舒克\Desktop\作业\README.md`

## 一、项目概述（MVP）
目标：实现一个最小可交付的个人信息展示与管理系统，包含：
- 用户注册 / 登录（密码哈希 + JWT）
- 个人信息查看与编辑（full_name、email、phone、bio）
- 管理员查看用户列表（只读或简单操作）
- 前端页面：登录、注册、个人页、用户列表

技术栈（推荐）
- 后端：Python + FastAPI + SQLModel + SQLite
- 前端：Vue 3 + Vite + Vue Router + Axios
- 认证：JWT（python-jose）
- 版本控制：Git（建议 GitHub/Gitee）

## 二、目录结构（推荐）
- backend/
  - main.py
  - models.py
  - crud.py
  - auth.py
  - db.py
  - requirements.txt
- frontend/
  - package.json
  - src/
    - main.js
    - App.vue
    - router.js
    - api.js
    - views/
      - Login.vue
      - Register.vue
      - Profile.vue
      - Users.vue
- db.sqlite (运行后生成)
- README.md（本文件）
- commands.txt（可选：常用命令）

## 三、快速启动（Windows）
1. 打开 PowerShell 或 CMD，进入项目根：
   cd "c:\Users\舒克\Desktop\作业"

2. 后端（推荐在 backend 目录执行）：
   ```
   python -m venv env
   .\env\Scripts\activate
   pip install -r backend\requirements.txt
   # 如果没有 requirements.txt，安装：
   pip install fastapi uvicorn sqlmodel[sqlite] python-jose[cryptography] passlib[bcrypt] python-multipart
   uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
   ```
   打开浏览器访问：http://127.0.0.1:8000/docs

3. 前端（需要 Node.js）：
   ```
   cd frontend
   npm install
   npm run dev
   ```
   默认 Vite 地址示例：http://localhost:5173

注意：若出现跨域（CORS）错误，在 backend/main.py 添加 CORS 中间件允许本地前端地址。

## 四、后端文件说明（快速参考）
- db.py：创建 engine、Session 和 init_db(engine)
- models.py：定义 SQLModel 表（User）
- auth.py：密码哈希（passlib）、JWT 签发/解析、依赖 get_current_user
- crud.py：封装用户增删改查的函数
- main.py：注册路由（/register, /login, /me, /users）

示例 User 模型字段：
- id: int
- username: str
- password_hash: str
- is_admin: bool
- full_name: str | null
- email: str | null
- phone: str | null
- bio: str | null

## 五、API 规范（简化版）
- POST /register
  - body: { "username": "...", "password": "..." }
  - success: 201 { "id":1, "username":"..." }

- POST /login
  - body: { "username": "...", "password": "..." }
  - success: 200 { "access_token":"<jwt>", "token_type":"bearer" }

- GET /me
  - header: Authorization: Bearer <token>
  - success: 200 { user fields }

- PUT /me
  - header: Authorization: Bearer <token>
  - body: { "full_name": "...", "email": "...", "phone": "...", "bio": "..." }

- GET /users  (需管理员)
  - header: Authorization: Bearer <token>
  - success: 200 [ {user}, ... ]

示例请求头：
Authorization: Bearer eyJ...

## 六、前端关键点
- api.js：封装 axios 实例与函数（register, login, getMe, updateMe, getUsers）
- 登录后将 token 保存在 localStorage（key: access_token），在 axios 请求头中注入 Authorization
- router.js：为受保护路由添加路由守卫，检查 token 并请求 /me 验证
- UI 简洁即可，重点功能可用原始表单实现

示例 axios 调用（简要）：
export function getMe(token){ return api.get('/me', { headers: { Authorization: `Bearer ${token}` } }); }

## 七、开发与交付计划（4 周精简）
- 第0天：保存本 README，初始化 Git（git init），创建 backend/frontend 目录
- 第1周：环境搭建、后端骨架、能运行 /docs、实现 register/login（返回 JWT）
- 第2周：实现 /me 的读取与更新，管理员 /users，编写 crud 单元函数
- 第3周：前端实现页面并联调（登录/注册/个人页/用户列表）
- 第4周：修复问题、写结课报告（需求、架构、API 列表、部署步骤、截图）、提交仓库

每日提交建议（commit message 示例）：
- feat: init backend skeleton
- feat: add user model and db init
- feat: implement register and login
- feat: init frontend vite scaffold
- feat: implement login and profile pages
- docs: add README and report draft

## 八、测试与常见问题
- 推荐测试工具：pytest（后端），httpx 测试 API
- 常见问题排查：
  - 后端无法启动：确保虚拟环境激活并安装依赖
  - sqlite 路径错误：在 Windows 下使用绝对路径，形如 sqlite:///C:\\Users\\舒克\\Desktop\\作业\\db.sqlite
  - CORS：在 FastAPI 中添加允许前端 origin 的 CORS 设置
  - Token 无效：检查前端 header 格式是否为 "Bearer <token>"

## 九、上下文恢复模板（复制粘贴到新聊天）
在新聊天里把下面格式原样粘贴，我会立刻接上并给出下一步代码或修复建议：

项目名: 个人信息管理系统  
本地路径: c:\Users\舒克\Desktop\作业  
当前分支: <branch-name>  
最后一次提交 (git log -1 --oneline): <commit-hash message>  

后端状态:
- 是否能运行: (yes/no)
- 启动命令: uvicorn backend.main:app --reload
- 最近实现的 endpoint 列表: (例如) /register, /login, /me
- 数据库文件存在: (db.sqlite yes/no)
- 已实现关键文件: (models.py / auth.py / crud.py / main.py)

前端状态:
- 是否能运行: (yes/no)
- 启动命令: npm run dev (in frontend)
- 实现页面: (login/profile/users)
- 已实现关键文件: (api.js / router.js / views/...)

已知问题与错误信息（粘贴控制台或终端输出）:

下一步目标（短句）:

我收到上述信息后会直接给出：
- 需要的完整代码文件（带 filepath 注释，可直接保存）
- 或 修复指令与命令
- 或 生成结课报告段落与截图指南

## 十、我现在能直接为你生成（选其一）
请回复其中一项：
- 后端骨架（models/auth/crud/main，含 JWT 示例与 db init）
- 前端骨架（登录/注册/个人页/路由守卫，含 api.js）
- 结课报告模板（学校格式，带截图占位与示例文字）

保存完本文件并确认要生成哪一项时回复（例如）`后端骨架`，我会生成可直接保存的文件内容。

## 附：可行性与阶段任务（目的清晰、可执行）

说明：下面给出更精简、可操作性更强的阶段任务。每阶段明确目的、产出、时间估算、每天检查点与验收标准；严格按“先后端后前端、先最小可行产品（MVP）”原则执行，减少风险。

阶段 A — 准备与确认（2 天）
- 目的：确保环境、版本控制、项目结构就绪，明确最小交付范围（MVP）。
- 产出：
  - Git 仓库（初始 commit）
  - backend/ frontend/ README.md（本文件）
  - 确定 MVP 列表：注册/登录、个人信息查看/编辑、管理员用户列表、最简前端页面
- 时间：2 天
- 每日检查点：
  - Day1：git init、目录创建、Python/Node 环境确认
  - Day2：填写 MVP 列表、记录依赖（requirements.txt、package.json）
- 验收：能运行空后端（uvicorn 启动）和空前端（vite dev 启动），并有初始 commit
- 推荐提交：
  - chore: init repo and project structure

阶段 B — 后端实现核心 API（6 天）
- 目的：实现稳定的后端基础，所有业务由 API 支持；优先接口可测。
- 产出：
  - db.py、models.py（User）、auth.py（密码 + JWT）、crud.py、main.py（/register /login /me /users）
  - db.sqlite（含示例用户）
  - 后端启动说明与 /docs 截图
- 时间：6 天（分解为每日小目标）
- 每日检查点：
  - Day1：创建 venv、安装依赖、实现 db.py 并能建表
  - Day2：实现 User 模型并初始化示例数据
  - Day3：实现 /register（密码哈希）并测试
  - Day4：实现 /login（返回 JWT）并测试
  - Day5：实现 /me GET 与 PUT（基于 JWT）
  - Day6：实现 /users（管理员权限），添加 CORS，完善错误处理
- 验收：
  - /docs 中能按流程执行：注册 -> 登录 -> 拿到 token -> 访问 /me -> 更新 /me
  - 管理员 token 能访问 /users，普通 token 不能
- 推荐提交：
  - feat: implement register and login
  - feat: add /me and admin /users

阶段 C — 前端实现与联调（7 天）
- 目的：用最小页面完成用户交互，能连通后端并演示完整流程。
- 产出：
  - frontend 基础项目（Vite）+ api.js（Axios）
  - 页面：Login.vue、Register.vue、Profile.vue、Users.vue
  - 路由与路由守卫（基于 localStorage token）
  - 联调记录与截图
- 时间：7 天
- 每日检查点：
  - Day1：vite 初始化项目、安装依赖
  - Day2：实现 api.js（register/login/getMe/updateMe/getUsers）
  - Day3：实现登录与注册页面，保存 token
  - Day4：实现 Profile 页面，显示/更新用户信息
  - Day5：实现 Users 页面（仅管理员可见）
  - Day6：路由守卫、axios 拦截器与错误处理
  - Day7：端到端测试并修复联调问题
- 验收：
  - 浏览器中能完成：注册 -> 登录 -> 查看/编辑个人信息 -> 管理员查看用户列表
- 推荐提交：
  - feat: add login/register pages
  - feat: add profile and users pages

阶段 D — 完善、测试与提交（5 天）
- 目的：修复 BUG、补充测试与撰写结课报告，保证可展示的交付物。
- 产出：
  - 后端基础测试（pytest + httpx）
  - 报告文档（需求、架构、API 列表、运行步骤、截图）
  - 最终提交（整洁的 commit 历史）
- 时间：5 天
- 每日检查点：
  - Day1：修复前端/后端剩余问题
  - Day2：编写后端简单测试用例（注册、登录、受保护接口）
  - Day3：准备并截取关键截图（/docs、主要页面）
  - Day4：撰写并完善结课报告（README 或单独 document）
  - Day5：整理仓库、添加 .gitignore、最终提交
- 验收：
  - 本地能完整演示 MVP 流程
  - 报告包含关键截图与 API 列表，能按步骤复现项目
- 推荐提交：
  - test: add basic api tests
  - docs: add final report and screenshots

关键风险与缓解
- 风险：时间不足导致功能不完整
  - 缓解：严格执行 MVP，取消非必要功能（如文件上传、复杂角色管理）
- 风险：联调出现跨域或 token 问题
  - 缓解：后端先加入 CORS，前端使用 axios 拦截器统一注入 Authorization
- 风险：环境依赖问题（Node/Python 版本）
  - 缓解：在 README 写明推荐版本（Python 3.10+、Node 16+），并提供安装命令

每日提交与记录模板（复制进 commit 描述或 notes）
- 今日目标：简短一句话
- 已完成：列点说明
- 遇到的问题：简要描述 + 截图路径
- 下步计划：简短一句话

如何交接给我（继续协助）
- 每阶段完成后，将“上下文恢复模板”按实填写并粘贴到新聊天，我会基于最新状态给出下一步代码、修复或报告内容。
- 若要我现在直接生成某阶段的代码骨架，请回复：`后端骨架` 或 `前端骨架` 或 `测试与报告模板` 。