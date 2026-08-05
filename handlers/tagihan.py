from telegram import Update
from telegram.ext import (
    ContextTypes,
    ConversationHandler,
)

from services.api import (
    get_bulan,
    get_dashboard_tagihan,
)

from keyboards.bulan import keyboard_bulan
from keyboards.main_menu import keyboard_main

from states import PILIH_BULAN_TAGIHAN


def rupiah(angka):
    return "Rp{:,.0f}".format(angka).replace(",", ".")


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

        return ConversationHandler.END

    context.user_data["bulan_tagihan"] = hasil["data"]

    await update.message.reply_text(

        "🏠 <b>Pilih Bulan Dashboard Tagihan</b>",

        parse_mode="HTML",

        reply_markup=keyboard_bulan(
            hasil["data"]
        )

    )

    return PILIH_BULAN_TAGIHAN


async def pilih_bulan_tagihan(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text

    if text == "❌ Batal":

        await update.message.reply_text(
            "Menu Utama",
            reply_markup=keyboard_main()
        )

        return ConversationHandler.END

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

        return PILIH_BULAN_TAGIHAN

    hasil = get_dashboard_tagihan(

        pilih["bulan"],

        pilih["tahun"]

    )

    if not hasil["success"]:

        await update.message.reply_text(

            f"❌ {hasil['message']}"

        )

        return ConversationHandler.END

    data = hasil["data"]

    pesan = f"""
🏠 <b>Dashboard Tagihan</b>

📅 {pilih['label']}

━━━━━━━━━━━━━━━━━━

💰 <b>Total Tagihan</b>

{rupiah(data["totalSudah"] + data["totalBelum"])}

💳 <b>Sudah Dibayar</b>

{rupiah(data["totalSudah"])}

💸 <b>Sisa</b>

{rupiah(data["totalBelum"])}

📊 <b>Progress Keseluruhan</b>

{progress_bar(data["progress"])}

{data["progress"]}%

━━━━━━━━━━━━━━━━━━
"""

    for item in data["data"]:

        # ==========================
        # CICILAN
        # ==========================

        if item["jenis"] == "Cicilan":

            icon = "🟢" if item["status"] == "Lunas" else "🟡"

            pesan += f"""
💻 <b>{item['nama']}</b>

💳 Cicilan ke-{item['cicilanKe']} dari {item['totalCicilan']}

{progress_bar(item['progress'])}

{item['progress']}%

💰 {rupiah(item['sudahDibayar'])} / {rupiah(item['totalTagihan'])}

📅 Sisa {item['sisaCicilan']} cicilan

{icon} {item['status']}

━━━━━━━━━━━━━━━━━━
"""

        # ==========================
        # TAGIHAN TETAP
        # ==========================

        else:

            icon = "🟢" if item["status"] == "Lunas" else "🔴"

            pesan += f"""
🏠 <b>{item['nama']}</b>

{progress_bar(item['progress'])}

{item['progress']}%

💰 {rupiah(item['sudahDibayar'])} / {rupiah(item['totalTagihan'])}

💸 Sisa {rupiah(item['sisaNominal'])}

{icon} {item['status']}

━━━━━━━━━━━━━━━━━━
"""

    await update.message.reply_text(

        pesan,

        parse_mode="HTML",

        reply_markup=keyboard_main()

    )

    return ConversationHandler.END
