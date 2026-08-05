from telegram import Update, ReplyKeyboardRemove
from telegram.ext import ContextTypes

from keyboards.main_menu import main_menu
from services.api import tambah_transaksi

from states import (
    INPUT_NOMINAL,
    INPUT_KETERANGAN,
    END
)


async def pilih_kategori(update: Update, context: ContextTypes.DEFAULT_TYPE):

    kategori = update.message.text

    if kategori == "❌ Batal":

        await update.message.reply_text(
            "❌ Transaksi dibatalkan.",
            reply_markup=main_menu()
        )

        context.user_data.clear()

        return END

    # Hapus emoji
    if " " in kategori:
        kategori = kategori.split(" ", 1)[1]

    context.user_data["kategori"] = kategori

    await update.message.reply_text(
        "💰 Masukkan nominal.\n\nContoh:\n25000",
        reply_markup=ReplyKeyboardRemove()
    )

    return INPUT_NOMINAL


async def input_nominal(update: Update, context: ContextTypes.DEFAULT_TYPE):

    nominal = (
        update.message.text
        .replace(".", "")
        .replace(",", "")
        .replace("Rp", "")
        .replace("rp", "")
        .strip()
    )

    if not nominal.isdigit():

        await update.message.reply_text(
            "❌ Nominal harus berupa angka.\n\nContoh:\n25000"
        )

        return INPUT_NOMINAL

    context.user_data["nominal"] = int(nominal)

    await update.message.reply_text(
        "📝 Masukkan keterangan."
    )

    return INPUT_KETERANGAN


async def input_keterangan(update: Update, context: ContextTypes.DEFAULT_TYPE):

    context.user_data["keterangan"] = update.message.text

    hasil = tambah_transaksi(

        context.user_data["jenis"],
        context.user_data["kategori"],
        context.user_data["nominal"],
        context.user_data["keterangan"]

    )

    if hasil["success"]:

        nominal = "{:,}".format(
            context.user_data["nominal"]
        ).replace(",", ".")

        await update.message.reply_text(

            f"""✅ Transaksi berhasil disimpan

Jenis :
{context.user_data["jenis"]}

Kategori :
{context.user_data["kategori"]}

Nominal :
Rp{nominal}

Keterangan :
{context.user_data["keterangan"]}""",

            reply_markup=main_menu()

        )

    else:

        await update.message.reply_text(

            f"""❌ Gagal menyimpan transaksi

{hasil["message"]}""",

            reply_markup=main_menu()

        )

    context.user_data.clear()

    return END