from telegram import Update
from telegram.ext import ContextTypes

from keyboards.main_menu import keyboard_main


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    nama = update.effective_user.first_name

    teks = f"""
Halo {nama} 👋

Selamat datang di

💰 <b>FinanceBot V2</b>

Silakan pilih menu di bawah.
"""

    await update.message.reply_text(

        teks,

        parse_mode="HTML",

        reply_markup=keyboard_main()

    )
