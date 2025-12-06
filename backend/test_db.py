# filepath: backend/test_db.py
from db import create_db_and_tables, engine
from sqlmodel import Session, select
from models import User

def test_database():
    print("🔧 创建数据库和表...")
    create_db_and_tables()
    print("✅ 数据库创建成功！")
    
    # 检查表是否真的创建了
    with Session(engine) as session:
        # 尝试查询用户表（如果表不存在会报错）
        statement = select(User)
        result = session.exec(statement)
        users = result.all()
        print(f"📊 当前用户数量: {len(users)}")

if __name__ == "__main__":
    test_database()