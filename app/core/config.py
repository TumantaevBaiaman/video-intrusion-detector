import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent.parent

ENV = os.getenv("ENV", "production")

LOG_DIR = BASE_DIR / os.getenv("LOG_DIR", "logs")
LOG_FILE = LOG_DIR / os.getenv("LOG_FILE", "app.log")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

os.makedirs(LOG_DIR, exist_ok=True)

ZONE_FILE = os.getenv("ZONE_FILE", "data/restricted_zones.json")

INTRUSION_EXIT_DELAY = os.getenv("INTRUSION_EXIT_DELAY", 3)

VIDEO_PATH = BASE_DIR / os.getenv("VIDEO_PATH", "data/test.mp4")
MODEL_PATH = Path("models/yolov8s.pt")
