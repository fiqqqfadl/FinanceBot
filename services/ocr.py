import re
import requests

from config import OCR_API_KEY


OCR_URL = "https://api.ocr.space/parse/image"


def cari_nominal(text: str):

    if not text:
        return None

    text = text.replace(",", ".")

    # ============================
    # Cari setelah kata TOTAL
    # ============================

    pola_total = [

        r"TOTAL\s*[:\-]?\s*RP?\s*([\d\.]+)",

        r"GRAND\s*TOTAL\s*[:\-]?\s*RP?\s*([\d\.]+)",

        r"JUMLAH\s*[:\-]?\s*RP?\s*([\d\.]+)",

        r"TOTAL\s*BELANJA\s*[:\-]?\s*RP?\s*([\d\.]+)"

    ]

    for pola in pola_total:

        hasil = re.search(
            pola,
            text,
            re.IGNORECASE
        )

        if hasil:

            angka = hasil.group(1)

            angka = angka.replace(".", "")

            if angka.isdigit():

                return int(angka)

    # ============================
    # Fallback
    # Ambil angka terbesar
    # ============================

    semua = re.findall(

        r"\d[\d\.]{2,}",

        text

    )

    angka = []

    for item in semua:

        item = item.replace(".", "")

        if item.isdigit():

            angka.append(
                int(item)
            )

    if not angka:

        return None

    return max(angka)


def baca_nominal_gambar(image_bytes):

    try:

        response = requests.post(

            OCR_URL,

            files={

                "filename": (
                    "invoice.jpg",
                    image_bytes
                )

            },

            data={

                "apikey": OCR_API_KEY,

                "language": "eng",

                "isOverlayRequired": False,

                "OCREngine": 2,

                "scale": True

            },

            timeout=30

        )

        hasil = response.json()

        if not hasil.get("ParsedResults"):

            return {

                "success": False,

                "message": "OCR gagal.",

                "nominal": None,

                "text": ""

            }

        text = hasil["ParsedResults"][0].get(

            "ParsedText",

            ""

        )

        nominal = cari_nominal(

            text

        )

        return {

            "success": nominal is not None,

            "message": "OK" if nominal else "Nominal tidak ditemukan.",

            "nominal": nominal,

            "text": text

        }

    except Exception as e:

        return {

            "success": False,

            "message": str(e),

            "nominal": None,

            "text": ""

        }
