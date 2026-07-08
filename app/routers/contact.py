from fastapi import APIRouter, Request, HTTPException
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.models import ContactRequest, ContactResponse
from app.services.telegram import send_telegram_message
import re, logging

logger  = logging.getLogger(__name__)
limiter = Limiter(key_func=get_remote_address)
router  = APIRouter(prefix="/api", tags=["Contact"])

def is_valid_email(email: str) -> bool:
    return bool(re.match(r"^[^\s@]+@[^\s@]+\.[^\s@]+$", email))

@router.post("/contact", response_model=ContactResponse)
@limiter.limit("3/minute")
async def contact(request: Request, body: ContactRequest):
    if not body.name or len(body.name.strip()) < 2:
        raise HTTPException(status_code=422, detail="Name must be at least 2 characters.")
    if not is_valid_email(body.email):
        raise HTTPException(status_code=422, detail="Invalid email address.")
    if not body.message or len(body.message.strip()) < 10:
        raise HTTPException(status_code=422, detail="Message must be at least 10 characters.")

    success = await send_telegram_message(
        name=body.name.strip(),
        email=body.email.strip().lower(),
        message=body.message.strip(),
    )
    if not success:
        raise HTTPException(status_code=502, detail="Failed to send. Please email me directly.")

    return ContactResponse(success=True, message="Message sent! Malhar will get back to you soon.")

@router.get("/health")
async def health():
    return {"status": "ok", "version": "1.0.0"}