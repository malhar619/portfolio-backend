import httpx
import logging
import app.config as cfg

logger = logging.getLogger(__name__)

def escape(text: str) -> str:
    return text.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def build_message(name: str, email: str, message: str) -> str:
    return (
        "🔔 <b>New Portfolio Contact</b>\n"
        "━━━━━━━━━━━━━━━━━━━━━\n"
        f"👤 <b>Name:</b>  {escape(name)}\n"
        f"📧 <b>Email:</b> <code>{escape(email)}</code>\n"
        "━━━━━━━━━━━━━━━━━━━━━\n"
        f"💬 <b>Message:</b>\n{escape(message)}\n"
        "━━━━━━━━━━━━━━━━━━━━━\n"
        "📌 <i>Sent via malharkulkarni.dev</i>"
    )

async def send_telegram_message(name: str, email: str, message: str) -> bool:
    payload = {
        "chat_id": cfg.TELEGRAM_CHAT_ID,
        "text": build_message(name, email, message),
        "parse_mode": "HTML",
        "disable_web_page_preview": True,
    }
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            r = await client.post(cfg.TELEGRAM_API_URL, json=payload)
            r.raise_for_status()
            data = r.json()
            if not data.get("ok"):
                logger.error(f"Telegram error: {data}")
                return False
            logger.info(f"Telegram message sent for {email}")
            return True
    except Exception as e:
        logger.error(f"Telegram send failed: {e}")
        return False