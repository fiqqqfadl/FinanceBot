import re
import requests

from config import OCR_API_KEY

OCR_URL = "https://api.ocr.space/parse/image"


# =====================================
# NORMALISASI NOMINAL
# =====================================

def normalisasi_nominal(angka: str):

    if not angka:
        return None

    angka = angka.upper()

    angka = angka.replace("IDR", "")
    angka = angka.replace("RP", "")
    angka = angka.replace(" ", "")
    angka = angka.strip()

    # ==========================
    # Format:
    # 17.500,00
    # ==========================

    if "," in angka:

        kiri, kanan = angka.rsplit(",", 1)

        if len(kanan) == 2:

            angka = kiri

    # ==========================
    # Format:
    # 17,500.00
    # ==========================

    if "." in angka:

        kiri, kanan = angka.rsplit(".", 1)

        if len(kanan) == 2:

            angka = kiri

    # ==========================
    # Format:
    # 17.500.00
    # ==========================

    if angka.count(".") >= 2:

        bagian = angka.split(".")

        if len(bagian[-1]) == 2:

            angka = ".".join(bagian[:-1])

    angka = angka.replace(".", "")
    angka = angka.replace(",", "")

    if angka.isdigit():

        return int(angka)

    return None


# =====================================
# CARI NOMINAL
# =====================================

def cari_nominal(text: str):

    if not text:

        return None

    text = text.upper()

    print("=" * 60)
    print(text)
    print("=" * 60)

    baris = [

        x.strip()

        for x in text.splitlines()

        if x.strip()

    ]

    # =====================================
    # PRIORITAS TOTAL
    # =====================================

    keyword_total = [

        "GRAND TOTAL",

        "TOTAL BELANJA",

        "TOTAL",

        "JUMLAH",

        "NOMINAL"

    ]

    for i, line in enumerate(baris):

        if any(

            k in line

            for k in keyword_total

        ):

            semua = re.findall(

                r"(?:IDR|RP)?\s*([\d.,]+)",

                line

            )

            for item in semua:

                nilai = normalisasi_nominal(item)

                if nilai:

                    return nilai

            if i + 1 < len(baris):

                semua = re.findall(

                    r"(?:IDR|RP)?\s*([\d.,]+)",

                    baris[i + 1]

                )

                for item in semua:

                    nilai = normalisasi_nominal(item)

                    if nilai:

                        return nilai

    # =====================================
    # PRIORITAS IDR / RP
    # =====================================

    for i, line in enumerate(baris):

        if "IDR" in line or "RP" in line:

            semua = re.findall(

                r"(?:IDR|RP)\s*([\d.,]+)",

                line

            )

            for item in semua:

                nilai = normalisasi_nominal(item)

                if nilai:

                    return nilai

            # Kalau IDR sendirian
            if i + 1 < len(baris):

                semua = re.findall(

                    r"[\d.,]+",

                    baris[i + 1]

                )

                for item in semua:

                    nilai = normalisasi_nominal(item)

                    if nilai:

                        return nilai

    # =====================================
    # FALLBACK
    # =====================================

    kandidat = []

    semua = re.findall(

        r"\d[\d.,]{2,}",

        text

    )

    for item in semua:

        nilai = normalisasi_nominal(item)

        if nilai and 1000 <= nilai <= 100000000:

            kandidat.append(nilai)

    if kandidat:

        return max(kandidat)

    return None


# =====================================
# OCR
# =====================================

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

        if not hasil.get(

            "ParsedResults"

        ):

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

        print("\n========== HASIL OCR ==========")
        print(text)
        print("================================\n")

        nominal = cari_nominal(text)

        print("HASIL PARSER :", nominal)

        return {

            "success": nominal is not None,

            "message": "OK" if nominal else "Nominal tidak ditemukan.",

            "nominal": nominal,

            "text": text

        }

    except Exception as e:

        print(e)

        return {

            "success": False,

            "message": str(e),

            "nominal": None,

            "text": ""

        }
