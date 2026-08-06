import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

API_URL = os.getenv("API_URL")

OCR_API_KEY = os.getenv("OCR_API_KEY")

PORT = int(
    os.getenv("PORT", "8000")
)

WEBHOOK_URL = os.getenv("WEBHOOK_URL")

WEBHOOK_SECRET = os.getenv(
    "WEBHOOK_SECRET",
    ""
)

if not BOT_TOKEN:
    raise Exception(
        "BOT_TOKEN belum diisi"
    )

if not API_URL:
    raise Exception(
        "API_URL belum diisi"
    )

if not OCR_API_KEY:
    raise Exception(
        "OCR_API_KEY belum diisi"
    )
