import re
import requests

from config import OCR_API_KEY


OCR_URL = "https://api.ocr.space/parse/image"

OCR_TIMEOUT = 30


# ==========================================
# NORMALISASI NOMINAL
# ==========================================

def normalisasi_nominal(angka):

    if not angka:
        return None

    angka = str(angka).upper().strip()

    # Hapus mata uang jika masih ikut
    angka = re.sub(
        r"^(?:IDR|1DR|LDR|RP)\s*",
        "",
        angka
    )

    angka = angka.replace(" ", "")

    # ======================================
    # Format Indonesia
    # 31.000,00 -> 31000
    # ======================================

    if "," in angka:

        kiri, kanan = angka.rsplit(",", 1)

        if len(kanan) == 2 and kanan.isdigit():

            angka = kiri

    # ======================================
    # Format internasional
    # 31,000.00 -> 31000
    # ======================================

    if "." in angka:

        kiri, kanan = angka.rsplit(".", 1)

        if len(kanan) == 2 and kanan.isdigit():

            angka = kiri

    # ======================================
    # OCR kadang menghasilkan:
    # 31.000.00
    # ======================================

    if angka.count(".") >= 2:

        bagian = angka.split(".")

        if len(bagian[-1]) == 2:

            angka = ".".join(
                bagian[:-1]
            )

    # Hapus separator ribuan
    angka = angka.replace(".", "")
    angka = angka.replace(",", "")

    # Sisakan angka
    angka = re.sub(
        r"\D",
        "",
        angka
    )

    if not angka:
        return None

    try:

        nilai = int(angka)

    except ValueError:

        return None

    # Batas transaksi masuk akal
    if nilai < 1000:
        return None

    if nilai > 100000000:
        return None

    return nilai


# ==========================================
# CARI ANGKA DALAM TEKS
# ==========================================

def ambil_angka(text):

    if not text:
        return []

    hasil = re.findall(
        r"\d[\d.,]*",
        text
    )

    kandidat = []

    for angka in hasil:

        nilai = normalisasi_nominal(angka)

        if nilai:

            kandidat.append(nilai)

    return kandidat


# ==========================================
# CARI NOMINAL
# ==========================================

def cari_nominal(text):

    if not text:
        return None

    text = text.upper()

    # Normalisasi kesalahan OCR umum
    text = text.replace("I DR", "IDR")
    text = text.replace("1DR", "IDR")
    text = text.replace("LDR", "IDR")

    print()
    print("=" * 60)
    print("HASIL OCR:")
    print(text)
    print("=" * 60)

    # ======================================
    # PRIORITAS PALING TINGGI
    # IDR / RP + NOMINAL
    # ======================================

    pola_mata_uang = re.compile(

        r"\b(?:IDR|RP)\b"
        r"\s*[:\-]?\s*"
        r"([\d][\d.,]*)",

        re.IGNORECASE

    )

    matches = pola_mata_uang.findall(text)

    for angka in matches:

        nilai = normalisasi_nominal(angka)

        if nilai:

            print(
                "NOMINAL DARI IDR/RP:",
                nilai
            )

            return nilai

    # ======================================
    # IDR DAN NOMINAL BISA TERPISAH BARIS
    # ======================================

    baris = [

        line.strip()

        for line in text.splitlines()

        if line.strip()

    ]

    for i, line in enumerate(baris):

        if re.search(
            r"\b(?:IDR|RP)\b",
            line
        ):

            # Baris berikutnya
            if i + 1 < len(baris):

                kandidat = ambil_angka(
                    baris[i + 1]
                )

                if kandidat:

                    print(
                        "NOMINAL BARIS SETELAH IDR:",
                        kandidat[0]
                    )

                    return kandidat[0]

            # Dua baris berikutnya
            if i + 2 < len(baris):

                kandidat = ambil_angka(
                    baris[i + 2]
                )

                if kandidat:

                    print(
                        "NOMINAL 2 BARIS SETELAH IDR:",
                        kandidat[0]
                    )

                    return kandidat[0]

    # ======================================
    # PRIORITAS KEDUA
    # TOTAL / GRAND TOTAL
    # ======================================

    keyword_total = [

        "GRAND TOTAL",
        "TOTAL BELANJA",
        "TOTAL",
        "JUMLAH",
        "NOMINAL"

    ]

    for i, line in enumerate(baris):

        if not any(
            keyword in line
            for keyword in keyword_total
        ):
            continue

        kandidat = ambil_angka(line)

        if kandidat:

            print(
                "NOMINAL DARI TOTAL:",
                kandidat[0]
            )

            return kandidat[0]

        if i + 1 < len(baris):

            kandidat = ambil_angka(
                baris[i + 1]
            )

            if kandidat:

                print(
                    "NOMINAL SETELAH TOTAL:",
                    kandidat[0]
                )

                return kandidat[0]

    # ======================================
    # FALLBACK TERAKHIR
    # ======================================

    # Hanya digunakan kalau:
    # - tidak ada IDR
    # - tidak ada RP
    # - tidak ada TOTAL
    #
    # Jangan sampai tanggal 2026 dipilih
    # kalau ada nominal yang lebih jelas.

    kandidat = []

    for line in baris:

        angka = re.findall(
            r"\d[\d.,]{2,}",
            line
        )

        for item in angka:

            nilai = normalisasi_nominal(
                item
            )

            if nilai:

                kandidat.append(nilai)

    if kandidat:

        hasil = max(kandidat)

        print(
            "NOMINAL FALLBACK:",
            hasil
        )

        return hasil

    return None


# ==========================================
# OCR SPACE
# ==========================================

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

            timeout=OCR_TIMEOUT

        )

        response.raise_for_status()

        hasil = response.json()

        # ==================================
        # CEK ERROR OCR SPACE
        # ==================================

        if hasil.get(
            "IsErroredOnProcessing"
        ):

            pesan_error = hasil.get(
                "ErrorMessage",
                "OCR gagal memproses gambar."
            )

            if isinstance(
                pesan_error,
                list
            ):

                pesan_error = " ".join(
                    str(x)
                    for x in pesan_error
                )

            return {

                "success": False,

                "message": str(
                    pesan_error
                ),

                "nominal": None,

                "text": ""

            }

        parsed_results = hasil.get(
            "ParsedResults"
        )

        if not parsed_results:

            return {

                "success": False,

                "message": "OCR tidak menemukan teks.",

                "nominal": None,

                "text": ""

            }

        text = parsed_results[0].get(
            "ParsedText",
            ""
        )

        # ==================================
        # DEBUG
        # ==================================

        print()
        print("=" * 60)
        print("OCR SPACE RAW TEXT")
        print("=" * 60)
        print(text)
        print("=" * 60)

        nominal = cari_nominal(text)

        print(
            "HASIL AKHIR NOMINAL:",
            nominal
        )

        print("=" * 60)
        print()

        if nominal is None:

            return {

                "success": False,

                "message": (
                    "Nominal tidak ditemukan "
                    "dari hasil OCR."
                ),

                "nominal": None,

                "text": text

            }

        return {

            "success": True,

            "message": "OK",

            "nominal": nominal,

            "text": text

        }

    except requests.exceptions.Timeout:

        return {

            "success": False,

            "message": (
                "OCR.Space terlalu lama "
                "merespons."
            ),

            "nominal": None,

            "text": ""

        }

    except requests.exceptions.RequestException as e:

        return {

            "success": False,

            "message": str(e),

            "nominal": None,

            "text": ""

        }

    except Exception as e:

        print(
            "OCR ERROR:",
            e
        )

        return {

            "success": False,

            "message": str(e),

            "nominal": None,

            "text": ""

        }
