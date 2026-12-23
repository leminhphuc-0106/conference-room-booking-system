import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from utils.database import check_tables_exist, test_database_connection
from database.create_tables import create_tables

def main() -> None:
    test_database_connection()
    create_tables()
    check_tables_exist()


if __name__ == "__main__":
    main()
