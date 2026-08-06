import re
import requests

from config import OCR_API_KEY

OCR_URL = "https://api.ocr.space/parse/image"


def normalisasi_nominal(angka: str):

    angka = angka.strip()

    # ==========================
    # 17.500,00
    # ==========================

    if "," in angka:

        angka = angka.split(",")[0]

    # ==========================
    # 17.500.00
    # ==========================

    if angka.count(".") >= 2:

        bagian = angka.split(".")

        if len(bagian[-1]) == 2:

            angka = ".".join(
                bagian[:-1]
            )

    # ==========================
    # 17,500.00
    # ==========================

    if "." in angka and "," in angka:

        if angka.rfind(".") > angka.rfind(","):

            angka = angka.split(".")[0]

    angka = angka.replace(".", "")
    angka = angka.replace(",", "")

    if angka.isdigit():

        return int(angka)

    return None


def cari_nominal(text: str):

    if not text:

        return None

    text = text.upper()

    keywords = [

        "GRAND TOTAL",

        "TOTAL BELANJA",

        "TOTAL",

        "JUMLAH",

        "NOMINAL",

        "RP"

    ]

    kandidat = []

    # ==========================
    # Cari dekat keyword
    # ==========================

    for keyword in keywords:

        for hasil in re.finditer(

            keyword,

            text

        ):

            potongan = text[
                hasil.start():
                hasil.start() + 100
            ]

            semua = re.findall(

                r"\d[\d.,]{1,20}",

                potongan

            )

            for item in semua:

                nilai = normalisasi_nominal(item)

                if nilai and nilai >= 1000:

                    kandidat.append(
                        nilai
                    )

    if kandidat:

        return kandidat[0]

    # ==========================
    # Fallback
    # ==========================

    semua = re.findall(

        r"\d[\d.,]{1,20}",

        text

    )

    kandidat = []

    for item in semua:

        nilai = normalisasi_nominal(item)

        if nilai and nilai >= 1000:

            kandidat.append(
                nilai
            )

    if not kandidat:

        return None

    return max(kandidat)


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

        # ==========================
        # DEBUG OCR
        # ==========================

        print("=" * 60)
        print("HASIL OCR")
        print(text)
        print("=" * 60)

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
