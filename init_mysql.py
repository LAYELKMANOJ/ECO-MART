"""
Helper script to initialize the MySQL `ecocart_db` database and seed sample data
using PyMySQL (no `mysql` CLI on PATH required).
"""
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import pymysql

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))
load_dotenv(BASE_DIR / ".env")


def main():
    allow_sqlite = os.getenv("ALLOW_SQLITE_FALLBACK", "false").lower() == "true"
    db_password = os.getenv("DB_PASSWORD", "").strip()

    if not (allow_sqlite and not db_password):
        db_host = os.getenv("DB_HOST", "127.0.0.1")
        db_port = int(os.getenv("DB_PORT", "3306"))
        db_user = os.getenv("DB_USER", "root")
        db_name = os.getenv("DB_NAME", "ecocart_db")

        print(f"Connecting to MySQL at {db_host}:{db_port} as '{db_user}'...")
        try:
            conn = pymysql.connect(
                host=db_host,
                port=db_port,
                user=db_user,
                password=db_password,
                charset="utf8mb4",
                autocommit=True,
            )
            with conn.cursor() as cur:
                cur.execute(
                    f"CREATE DATABASE IF NOT EXISTS `{db_name}` "
                    "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
                )
            conn.close()
            print(f"Database `{db_name}` is ready.")
        except Exception as exc:
            print("\nCould not connect to MySQL Server.")
            print(f"Error: {exc}")
            print(
                "\nChecklist:\n"
                "1. Ensure MySQL Server (or XAMPP MySQL) is installed and running on port 3306.\n"
                "2. Check DB_USER and DB_PASSWORD in your .env file.\n"
                "3. Or set ALLOW_SQLITE_FALLBACK=true (with DB_PASSWORD empty) in .env to preview locally without MySQL."
            )
            raise SystemExit(1)

    from app import create_app
    from database.models import db
    from database.seed import seed_database

    app = create_app()
    with app.app_context():
        db.create_all()
        seed_database(Path(app.static_folder))
        print("Tables created and sample data seeded successfully!")


if __name__ == "__main__":
    main()
