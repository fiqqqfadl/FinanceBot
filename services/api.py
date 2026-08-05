import requests

from config import API_URL


def get_kategori(jenis):

    try:

        response = requests.get(
            API_URL,
            params={
                "action": "kategori",
                "jenis": jenis
            },
            timeout=10,
            allow_redirects=True
        )

        return response.json()

    except Exception as e:

        return {
            "success": False,
            "message": str(e),
            "data": []
        }


def tambah_transaksi(
    jenis,
    kategori,
    nominal,
    keterangan
):

    try:

        response = requests.post(
            API_URL,
            json={
                "action": "tambahTransaksi",
                "jenis": jenis,
                "kategori": kategori,
                "nominal": nominal,
                "keterangan": keterangan
            },
            timeout=10
        )

        return response.json()

    except Exception as e:

        return {
            "success": False,
            "message": str(e)
        }


def get_bulan():

    try:

        response = requests.get(
            API_URL,
            params={
                "action": "bulan"
            },
            timeout=10,
            allow_redirects=True
        )

        return response.json()

    except Exception as e:

        return {
            "success": False,
            "message": str(e),
            "data": []
        }


def get_dashboard(
    bulan,
    tahun
):

    try:

        response = requests.get(
            API_URL,
            params={
                "action": "dashboard",
                "bulan": bulan,
                "tahun": tahun
            },
            timeout=10,
            allow_redirects=True
        )

        return response.json()

    except Exception as e:

        return {
            "success": False,
            "message": str(e),
            "data": {}
        }
