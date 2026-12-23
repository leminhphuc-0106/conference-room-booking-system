from database.connection import engine
from models.base import Base

# Import toàn bộ models để đăng ký metadata
import models
def create_tables():
    try:
        Base.metadata.create_all(bind=engine)
        print("Create tables successfully!")

    except Exception as e:
        print(f"Create tables failed: {e}")
        raise


# if __name__ == "__main__":
#     create_tables()