# filepath: backend/crud.py
from sqlmodel import Session, select
from datetime import datetime
from models import User, BlogPost
from auth import get_password_hash, verify_password


def create_user(session: Session, username: str, password: str) -> User:
    """创建新用户"""
    # 检查用户名是否已存在
    existing_user = session.exec(select(User).where(User.username == username)).first()
    if existing_user:
        return None  # 用户名已存在

    # 创建新用户
    hashed_password = get_password_hash(password)
    user = User(
        username=username,
        password_hash=hashed_password
    )

    session.add(user)
    session.commit()
    session.refresh(user)
    return user


def get_user_by_username(session: Session, username: str) -> User:
    """根据用户名获取用户"""
    return session.exec(select(User).where(User.username == username)).first()


def authenticate_user(session: Session, username: str, password: str) -> User:
    """验证用户密码"""
    user = get_user_by_username(session, username)
    if not user:
        return None
    if not verify_password(password, user.password_hash):
        return None
    return user


def update_user_profile(session: Session, user: User, full_name: str = None, email: str = None,
                        phone: str = None, bio: str = None, avatar: str = None) -> User:
    """更新用户个人信息"""
    if full_name is not None:
        user.full_name = full_name
    if email is not None:
        user.email = email
    if phone is not None:
        user.phone = phone
    if bio is not None:
        user.bio = bio
    if avatar is not None:
        user.avatar = avatar

    user.updated_at = datetime.utcnow()
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


def get_all_users(session: Session) -> list[User]:
    """获取所有用户列表（管理员用）"""
    return session.exec(select(User)).all()

def create_post(session: Session, title: str, content: str, author_id: int, author_name: str) -> BlogPost:
    """创建博客文章"""
    post = BlogPost(
        title=title,
        content=content,
        summary=content[:100] + "..." if len(content) > 100 else content,
        author_id=author_id,
        author_name=author_name
    )
    session.add(post)
    session.commit()
    session.refresh(post)
    return post

def get_all_posts(session: Session) -> list[BlogPost]:
    """获取所有文章"""
    return session.exec(select(BlogPost).order_by(BlogPost.created_at.desc())).all()

def get_post_by_id(session: Session, post_id: int) -> BlogPost:
    """获取单篇文章"""
    return session.get(BlogPost, post_id)

def delete_post(session: Session, post: BlogPost):
    """删除文章"""
    session.delete(post)
    session.commit()