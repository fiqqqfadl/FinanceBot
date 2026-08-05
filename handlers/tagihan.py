from telegram import Update
from telegram.ext import ContextTypes

from services.api import (
    get_bulan,
    get_dashboard_tagihan,
)

from keyboards.bulan import keyboard_bulan
from keyboards.main_menu import keyboard_main


def rupiah(angka):

    return "Rp{:,.0f}".format(
        angka
    ).replace(",", ".")


def progress_bar(progress):

    total = 10

    isi = round(progress / 10)

    return "█" * isi + "░" * (total - isi)


async def tagihan(update: Update, context: ContextTypes.DEFAULT_TYPE):

    hasil = get_bulan()

    if not hasil["success"]:

        await update.message.reply_text(
            f"❌ {hasil['message']}"
        )

        return

    context.user_data["bulan_tagihan"] = hasil["data"]

    await update.message.reply_text(

        "🏠 <b>Pilih Bulan Tagihan</b>",

        parse_mode="HTML",

        reply_markup=keyboard_bulan(
            hasil["data"]
        )

    )


async def pilih_bulan_tagihan(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text

    bulan_list = context.user_data.get(
        "bulan_tagihan",
        []
    )

    pilih = None

    for item in bulan_list:

        if text == f"📅 {item['label']}":

            pilih = item
            break

    if not pilih:

        await update.message.reply_text(
            "❌ Bulan tidak ditemukan."
        )

        return

    hasil = get_dashboard_tagihan(
        pilih["bulan"],
        pilih["tahun"]
    )

    if not hasil["success"]:

        await update.message.reply_text(
            hasil["message"]
        )

        return

    data = hasil["data"]

    pesan = f"""
🏠 <b>Dashboard Tagihan</b>

📅 {pilih['label']}

━━━━━━━━━━━━━━

💰 <b>Total Tagihan</b>

{rupiah(data["totalSudah"] + data["totalBelum"])}

━━━━━━━━━━━━━━

💳 <b>Sudah Dibayar</b>

{rupiah(data["totalSudah"])}

━━━━━━━━━━━━━━

💸 <b>Sisa</b>

{rupiah(data["totalBelum"])}

━━━━━━━━━━━━━━

📈 <b>Progress</b>

{progress_bar(data["progress"])}

{data["progress"]}%
"""

    for item in data["data"]:

        status = "✅ Lunas"

        if item["sisa"] > 0:

            status = f"💸 Sisa {rupiah(item['sisa'])}"

        pesan += f"""

━━━━━━━━━━━━━━

🏠 <b>{item['nama']}</b>

{progress_bar(item['progress'])}

{rupiah(item['dibayar'])} / {rupiah(item['total'])}

{status}
"""

    await update.message.reply_text(

        pesan,

        parse_mode="HTML",

        reply_markup=keyboard_main()

    )
