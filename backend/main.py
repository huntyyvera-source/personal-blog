# filepath: backend/main.py
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session
from typing import List

from db import get_session, create_db_and_tables
from models import User, BlogPost
from auth import create_access_token, verify_token, get_password_hash
from crud import create_user, authenticate_user, update_user_profile, get_all_users, create_post, get_all_posts, get_post_by_id, delete_post
from pydantic import BaseModel

class UserCreate(BaseModel):
    username: str
    password: str

class PostCreate(BaseModel):
    title: str
    content: str

# 创建FastAPI应用
app = FastAPI(title="个人信息管理系统")

# 添加CORS中间件（允许前端访问）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vite默认端口
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 依赖函数：获取当前用户
async def get_current_user(token: str, session: Session = Depends(get_session)):
    payload = verify_token(token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="无效的令牌"
        )

    username = payload.get("sub")
    user = session.exec(Session.select(User).where(User.username == username)).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户不存在"
        )
    return user


# 启动时创建数据库表
@app.on_event("startup")
def on_startup():
    create_db_and_tables()


# 测试接口
@app.get("/")
def read_root():
    return {"message": "个人信息管理系统API"}


# 用户注册
@app.post("/register")
def register(user_data: UserCreate, session: Session = Depends(get_session)):
    user = create_user(session, user_data.username, user_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="用户名已存在"
        )
    return {"id": user.id, "username": user.username, "message": "注册成功"}


# 用户登录
@app.post("/login")
def login(user_data: UserCreate, session: Session = Depends(get_session)):
    user = authenticate_user(session, user_data.username, user_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误"
        )

    access_token = create_access_token(data={"sub": user.username})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_id": user.id,
        "username": user.username
    }


# 博客文章接口

@app.get("/posts", response_model=List[BlogPost])
def read_posts(session: Session = Depends(get_session)):
    return get_all_posts(session)

@app.post("/posts", response_model=BlogPost)
def create_new_post(
    post_data: PostCreate,
    current_user: User = Depends(get_current_user), 
    session: Session = Depends(get_session)
):
    return create_post(session, post_data.title, post_data.content, current_user.id, current_user.username)

@app.get("/posts/{post_id}", response_model=BlogPost)
def read_post(post_id: int, session: Session = Depends(get_session)):
    post = get_post_by_id(session, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="文章未找到")
    return post

@app.delete("/posts/{post_id}")
def delete_existing_post(
    post_id: int, 
    current_user: User = Depends(get_current_user), 
    session: Session = Depends(get_session)
):
    post = get_post_by_id(session, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="文章未找到")
    if post.author_id != current_user.id and not current_user.is_admin:
        raise HTTPException(status_code=403, detail="没有权限删除此文章")
    delete_post(session, post)
    return {"message": "删除成功"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)