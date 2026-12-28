#Cung cấp 1 database Session
from collections.abc import Generator
from sqlalchemy.orm import Session
from app.database.connection import SessionLocal

#Tạo session cho mỗi lần làm việc với database
def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()