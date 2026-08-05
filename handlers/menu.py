from telegram import Update
from telegram.ext import ContextTypes

from services.api import (
    get_kategori,
    get_dashboard
)

from keyboards.kategori import keyboard_kategori

from states import PILIH_KATEGORI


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

        return

    context.user_data["jenis"] = jenis

    hasil = get_kategori(jenis)

    if not hasil["success"]:

        await update.message.reply_text(

            f"❌ {hasil['message']}"

        )

        return

    await update.message.reply_text(

        f"Silakan pilih kategori {jenis.lower()}",

        reply_markup=keyboard_kategori(
            hasil["data"]
        )

    )

    return PILIH_KATEGORI


async def dashboard(update: Update, context: ContextTypes.DEFAULT_TYPE):

    hasil = get_dashboard()

    if not hasil["success"]:

        await update.message.reply_text(
            f"❌ {hasil['message']}"
        )

        return

    data = hasil["data"]

    saldo = data["saldo"]
    selisih = data["selisih"]

    if saldo >= 0:
        icon_saldo = "🟢"
    else:
        icon_saldo = "🔴"

    if selisih >= 0:
        status = "🟢 Surplus"
    else:
        status = "🔴 Defisit"

    text = f"""
📊 <b>Finance Dashboard</b>

━━━━━━━━━━━━━━━━━━

💰 <b>Total Saldo</b>

{icon_saldo} {rupiah(saldo)}

━━━━━━━━━━━━━━━━━━

📈 <b>Pemasukan Bulan Ini</b>

{rupiah(data["monthIncome"])}

📉 <b>Pengeluaran Bulan Ini</b>

{rupiah(data["monthExpense"])}

━━━━━━━━━━━━━━━━━━

<b>{status}</b>

{rupiah(selisih)}

━━━━━━━━━━━━━━━━━━

📋 <b>Total Transaksi</b>

{data["total"]} transaksi
"""

    await update.message.reply_text(
        text,
        parse_mode="HTML"
    )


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

        parse_mode="HTML"

    )