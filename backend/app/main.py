import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from app.database.test_connection import test_database_connection


def main() -> None:
    test_database_connection()


if __name__ == "__main__":
    main()
