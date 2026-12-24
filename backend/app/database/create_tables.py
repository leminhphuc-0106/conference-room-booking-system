from app.database.connection import engine
from app.models.base import Base

# Import toàn bộ models để đăng ký metadata
from app import  models
def create_tables():
    try:
        Base.metadata.create_all(bind=engine)
        print("Create tables successfully!")

    except Exception as e:
        print(f"Create tables failed: {e}")
        raise

