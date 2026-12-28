from sqlalchemy import create_engine
from app.config.settings import settings
from sqlalchemy.orm import sessionmaker

#Tạo engine kết nối với CSDL
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    echo=True
)


SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)