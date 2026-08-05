from telegram import Update, ReplyKeyboardRemove
from telegram.ext import ContextTypes

from keyboards.main_menu import keyboard_main
from services.api import tambah_transaksi

from states import (
    INPUT_NOMINAL,
    INPUT_KETERANGAN,
    END
)


def rupiah(angka):

    return "Rp{:,.0f}".format(
        angka
    ).replace(",", ".")


def progress_bar(progress):

    total = 10

    isi = round(progress / 10)

    return "█" * isi + "░" * (total - isi)


async def pilih_kategori(update: Update, context: ContextTypes.DEFAULT_TYPE):

    kategori = update.message.text

    if kategori == "❌ Batal":

        await update.message.reply_text(

            "❌ Transaksi dibatalkan.",

            reply_markup=keyboard_main()

        )

        context.user_data.clear()

        return END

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

        nominal = rupiah(
            context.user_data["nominal"]
        )

        pesan = f"""✅ <b>Transaksi Berhasil</b>

━━━━━━━━━━━━━━━━━━

📌 <b>Jenis</b>

{context.user_data["jenis"]}

📂 <b>Kategori</b>

{context.user_data["kategori"]}

💰 <b>Nominal</b>

{nominal}

📝 <b>Keterangan</b>

{context.user_data["keterangan"]}
"""

        tagihan = hasil["data"].get("tagihan")

        if tagihan:

            pesan += f"""

━━━━━━━━━━━━━━━━━━

🏠 <b>Pembayaran Tagihan</b>

{tagihan["nama"]}

{progress_bar(tagihan["progress"])}

{tagihan["progress"]}%

💳 Dibayar

{rupiah(tagihan["dibayar"])}

💸 Sisa

{rupiah(tagihan["sisa"])}
"""

        await update.message.reply_text(

            pesan,

            parse_mode="HTML",

            reply_markup=keyboard_main()

        )

    else:

        await update.message.reply_text(

            f"""❌ Gagal menyimpan transaksi

{hasil["message"]}""",

            reply_markup=keyboard_main()

        )

    context.user_data.clear()

    return END
