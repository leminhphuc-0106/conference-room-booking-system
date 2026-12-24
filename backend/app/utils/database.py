# Kiểm tra các bảng đã có
def check_tables_exist() -> bool:
    from sqlalchemy import inspect
    from app.database.connection import engine
    inspector = inspect(engine)

    tables = inspector.get_table_names()

    print(tables)

#Kiểm tra kết nối
def test_database_connection():
    from sqlalchemy import text
    from app.database.connection import engine
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            print("Database connected:", result.scalar())

    except Exception as e:
        print("Database connection failed:", e)


