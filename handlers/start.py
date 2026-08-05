from telegram import Update
from telegram.ext import ContextTypes

from keyboards.main_menu import main_menu


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    nama = update.effective_user.first_name

    teks = f"""
👋 Halo, <b>{nama}</b>!

💰 <b>FinanceBot</b>

Asisten keuangan pribadi untuk membantu mengelola pemasukan, pengeluaran, tagihan, dan cicilan dalam satu tempat.

━━━━━━━━━━━━━━━━━━

📊 <b>Fitur Utama</b>

• 💵 Catat pemasukan
• 💸 Catat pengeluaran
• 📈 Dashboard Keuangan
• 🏠 Tagihan & Cicilan

━━━━━━━━━━━━━━━━━━

✨ <i>Semua keuanganmu, dalam satu chat.</i>

Silakan pilih menu di bawah untuk memulai.
"""

    await update.message.reply_text(
        teks,
        parse_mode="HTML",
        reply_markup=main_menu()
    )
