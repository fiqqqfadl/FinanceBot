from telegram import Update
from telegram.ext import (
    ContextTypes,
    ConversationHandler
)

from services.api import (
    get_kategori,
    get_dashboard,
    get_bulan
)

from keyboards.kategori import keyboard_kategori
from keyboards.bulan import keyboard_bulan
from keyboards.main_menu import keyboard_main

from states import (
    PILIH_BULAN,
    PILIH_KATEGORI
)


def rupiah(angka):

    return "Rp{:,.0f}".format(
        abs(angka)
    ).replace(",", ".")


async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text

    if text == "➖ Pengeluaran":

        jenis = "Pengeluaran"

    elif text == "➕ Pemasukan":

        jenis = "Pemasukan"

    else:

        return ConversationHandler.END

    context.user_data["jenis"] = jenis

    hasil = get_kategori(jenis)

    if not hasil["success"]:

        await update.message.reply_text(

            f"❌ {hasil['message']}"

        )

        return ConversationHandler.END

    await update.message.reply_text(

        f"Silakan pilih kategori {jenis.lower()}",

        reply_markup=keyboard_kategori(
            hasil["data"]
        )

    )

    return PILIH_KATEGORI


async def dashboard(update: Update, context: ContextTypes.DEFAULT_TYPE):

    hasil = get_bulan()

    if not hasil["success"]:

        await update.message.reply_text(

            f"❌ {hasil['message']}"

        )

        return ConversationHandler.END

    context.user_data["bulan_list"] = hasil["data"]

    await update.message.reply_text(

        "📅 <b>Pilih Bulan Dashboard</b>",

        parse_mode="HTML",

        reply_markup=keyboard_bulan(
            hasil["data"]
        )

    )

    return PILIH_BULAN


async def pilih_bulan(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text

    if text == "❌ Batal":

        await update.message.reply_text(

            "Menu Utama",

            reply_markup=keyboard_main()

        )

        return ConversationHandler.END

    bulan_list = context.user_data.get(
        "bulan_list",
        []
    )

    pilih = None

    for item in bulan_list:

        if text == f"📅 {item['label']}":

            pilih = item
            break

    if pilih is None:

        await update.message.reply_text(
            "❌ Bulan tidak ditemukan."
        )

        return PILIH_BULAN

    hasil = get_dashboard(

        pilih["bulan"],

        pilih["tahun"]

    )

    if not hasil["success"]:

        await update.message.reply_text(

            f"❌ {hasil['message']}",

            reply_markup=keyboard_main()

        )

        return ConversationHandler.END

    data = hasil["data"]

    saldo = data["saldo"]
    selisih = data["selisih"]

    icon_saldo = "🟢" if saldo >= 0 else "🔴"
    status = "🟢 Surplus" if selisih >= 0 else "🔴 Defisit"

    pesan = f"""
📊 <b>Dashboard {pilih['label']}</b>

━━━━━━━━━━━━━━━━━━

💰 <b>Total Saldo</b>

{icon_saldo} {rupiah(saldo)}

━━━━━━━━━━━━━━━━━━

📈 <b>Pemasukan</b>

{rupiah(data["monthIncome"])}

📉 <b>Pengeluaran</b>

{rupiah(data["monthExpense"])}

━━━━━━━━━━━━━━━━━━

<b>{status}</b>

{rupiah(selisih)}

━━━━━━━━━━━━━━━━━━

📋 <b>Total Transaksi</b>

{data["total"]} transaksi
"""

    await update.message.reply_text(

        pesan,

        parse_mode="HTML",

        reply_markup=keyboard_main()

    )

    return ConversationHandler.END


async def pengaturan(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(

        """⚙️ <b>Pengaturan</b>

🚧 Menu ini masih dalam pengembangan.

Fitur yang akan datang:

• 👤 Nama User
• 💱 Mata Uang
• 📤 Export Excel
• 📊 Reset Data
• ☁️ Backup

Coming Soon...
""",

        parse_mode="HTML",

        reply_markup=keyboard_main()

    )
