import requests

from config import API_URL

TIMEOUT = 30


# ===========================
# INTERNAL
# ===========================

def _get(params):

    try:

        response = requests.get(
            API_URL,
            params=params,
            timeout=TIMEOUT,
            allow_redirects=True
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:

        return {
            "success": False,
            "message": "Server Google Apps Script terlalu lama merespons (timeout 30 detik)."
        }

    except requests.exceptions.ConnectionError:

        return {
            "success": False,
            "message": "Tidak dapat terhubung ke Google Apps Script."
        }

    except Exception as e:

        return {
            "success": False,
            "message": str(e)
        }


def _post(data):

    try:

        response = requests.post(
            API_URL,
            json=data,
            timeout=TIMEOUT
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:

        return {
            "success": False,
            "message": "Server Google Apps Script terlalu lama merespons (timeout 30 detik)."
        }

    except requests.exceptions.ConnectionError:

        return {
            "success": False,
            "message": "Tidak dapat terhubung ke Google Apps Script."
        }

    except Exception as e:

        return {
            "success": False,
            "message": str(e)
        }


# ===========================
# KATEGORI
# ===========================

def get_kategori(jenis):

    return _get({

        "action": "kategori",

        "jenis": jenis

    })


# ===========================
# TRANSAKSI
# ===========================

def tambah_transaksi(

    jenis,

    kategori,

    nominal,

    keterangan

):

    return _post({

        "action": "tambahTransaksi",

        "jenis": jenis,

        "kategori": kategori,

        "nominal": nominal,

        "keterangan": keterangan

    })


# ===========================
# BULAN
# ===========================

def get_bulan():

    return _get({

        "action": "bulan"

    })


# ===========================
# DASHBOARD
# ===========================

def get_dashboard(

    bulan,

    tahun

):

    return _get({

        "action": "dashboard",

        "bulan": bulan,

        "tahun": tahun

    })


# ===========================
# DASHBOARD TAGIHAN
# ===========================

def get_dashboard_tagihan(

    bulan,

    tahun

):

    return _get({

        "action": "dashboardTagihan",

        "bulan": bulan,

        "tahun": tahun

    })


# ===========================
# TAGIHAN
# ===========================

def get_tagihan():

    return _get({

        "action": "tagihan"

    })


def tambah_tagihan(

    nama,

    nominal,

    jatuh_tempo,

    jenis

):

    return _post({

        "action": "tambahTagihan",

        "nama": nama,

        "nominal": nominal,

        "jatuhTempo": jatuh_tempo,

        "jenis": jenis

    })


def edit_tagihan(

    id,

    nama,

    nominal,

    jatuh_tempo,

    jenis

):

    return _post({

        "action": "editTagihan",

        "id": id,

        "nama": nama,

        "nominal": nominal,

        "jatuhTempo": jatuh_tempo,

        "jenis": jenis

    })


def hapus_tagihan(id):

    return _post({

        "action": "hapusTagihan",

        "id": id

    })


# ===========================
# PEMBAYARAN TAGIHAN
# ===========================

def bayar_tagihan(

    bulan,

    tahun,

    tagihan,

    nominal

):

    return _post({

        "action": "bayarTagihan",

        "bulan": bulan,

        "tahun": tahun,

        "tagihan": tagihan,

        "nominal": nominal

    })
