from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional
class User(SQLModel, table=True):
    """用户数据模型 - 根据前端设计需求定义"""
    
    # 主键和认证字段
    id: Optional[int] = Field(default=None, primary_key=True)
    #表示整数或空                           #数据库主键，唯一标识
    username: str = Field(index=True, unique=True, min_length=1, max_length=50)
    #index：创建索引，查询更快   unique：值唯一不重复 max，min：大小长度限制
    password_hash: str = Field(min_length=1)
    
    # 个人信息字段（对应前端布局）
    full_name: Optional[str] = Field(default=None, max_length=100)
    #文字展示，

    email: Optional[str] = Field(default=None, max_length=100)
    phone: Optional[str] = Field(default=None, max_length=20)
    bio: Optional[str] = Field(default=None, max_length=500)  # 个人简介
    avatar: Optional[str] = Field(default=None, max_length=200)  # 头像URL
    
    # 系统字段
    is_admin: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class BlogPost(SQLModel, table=True):
    """博客文章模型"""
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(max_length=200)
    content: str  # 文章内容
    summary: Optional[str] = Field(default=None, max_length=500) # 摘要
    author_id: Optional[int] = Field(default=None, foreign_key="user.id")
    author_name: Optional[str] = Field(default=None) # 冗余存一个名字方便显示
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)