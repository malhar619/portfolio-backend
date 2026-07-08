import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID   = os.getenv("TELEGRAM_CHAT_ID", "")
ALLOWED_ORIGINS    = os.getenv("ALLOWED_ORIGINS", "http://127.0.0.1:5500/", "https://malhark.netlify.app/").split(",")
APP_ENV            = os.getenv("APP_ENV", "development")
APP_VERSION        = "1.0.0"
APP_NAME           = "Malhar Portfolio API"
TELEGRAM_API_URL   = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
