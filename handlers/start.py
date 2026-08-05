from telegram import Update
from telegram.ext import ContextTypes

from keyboards.main_menu import main_menu


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    nama = update.effective_user.first_name

    teks = f"""
Halo {nama} 👋

Selamat datang di

💰 FinanceBot V2

Silakan pilih menu di bawah.
"""

    await update.message.reply_text(

        teks,

        reply_markup=main_menu()

    )