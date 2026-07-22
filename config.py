from pathlib import Path

APP_NAME = "Magazine AI"

APP_VERSION = "0.1.1"

ROOT_DIR = Path(__file__).parent

CACHE_DIR = ROOT_DIR / "cache"

LOG_DIR = ROOT_DIR / "logs"

IMAGE_DIR = ROOT_DIR / "image"

DATABASE_DIR = ROOT_DIR / "database"

SUPPORTED_IMAGES = [
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".webp"
]