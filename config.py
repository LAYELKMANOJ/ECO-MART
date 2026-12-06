import os
from pathlib import Path
from urllib.parse import quote_plus
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


def _build_database_uri() -> str:
    explicit_url = os.getenv("DATABASE_URL", "").strip()
    if explicit_url:
        return explicit_url

    db_password = os.getenv("DB_PASSWORD", "").strip()
    allow_sqlite = os.getenv("ALLOW_SQLITE_FALLBACK", "false").lower() == "true"

    if allow_sqlite and not db_password:
        return f"sqlite:///{(BASE_DIR / 'ecocart_local.db').as_posix()}"

    db_user = os.getenv("DB_USER", "root")
    db_host = os.getenv("DB_HOST", "127.0.0.1")
    db_port = os.getenv("DB_PORT", "3306")
    db_name = os.getenv("DB_NAME", "ecocart_db")
    encoded_user = quote_plus(db_user)
    encoded_pw = quote_plus(db_password)
    if db_password:
        return f"mysql+pymysql://{encoded_user}:{encoded_pw}@{db_host}:{db_port}/{db_name}?charset=utf8mb4"
    return f"mysql+pymysql://{encoded_user}@{db_host}:{db_port}/{db_name}?charset=utf8mb4"


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY") or os.urandom(32).hex()
    SQLALCHEMY_DATABASE_URI = _build_database_uri()
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True,
        "pool_recycle": 280,
    }

    UPLOAD_FOLDER = str(BASE_DIR / "static" / "uploads")
    PRODUCT_UPLOAD_FOLDER = str(BASE_DIR / "static" / "uploads" / "products")
    BANNER_UPLOAD_FOLDER = str(BASE_DIR / "static" / "uploads" / "banners")
    MAX_CONTENT_LENGTH = 8 * 1024 * 1024  # 8 MB
    ALLOWED_IMAGE_EXTENSIONS = {"png", "jpg", "jpeg", "webp", "svg"}

    FREE_SHIPPING_THRESHOLD = float(os.getenv("FREE_SHIPPING_THRESHOLD", "999"))
    FLAT_SHIPPING_FEE = float(os.getenv("FLAT_SHIPPING_FEE", "79"))
    LOW_STOCK_THRESHOLD = int(os.getenv("LOW_STOCK_THRESHOLD", "10"))
    PRODUCTS_PER_PAGE = 12


class TestConfig(Config):
    TESTING = True
    WTF_CSRF_ENABLED = False
    SECRET_KEY = "test-secret-key-ecocart"
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    SQLALCHEMY_ENGINE_OPTIONS = {}
