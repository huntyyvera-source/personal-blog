# filepath: backend/db.py
from sqlmodel import SQLModel, create_engine, Session
import os

# 数据库文件路径 - 使用绝对路径避免问题
db_path = os.path.join(os.path.dirname(__file__), "..", "db.sqlite")
db_url = f"sqlite:///{db_path}"

# 创建数据库引擎
engine = create_engine(db_url, echo=True)

def create_db_and_tables():
    """创建数据库和所有表"""
    SQLModel.metadata.create_all(engine)

def get_session():
    """获取数据库会话"""
    with Session(engine) as session:
        yield session