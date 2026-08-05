from telegram import ReplyKeyboardMarkup


def main_menu():

    keyboard = [

        ["➖ Pengeluaran", "➕ Pemasukan"],

        ["📊 Dashboard"],

        ["⚙️ Pengaturan"]

    ]

    return ReplyKeyboardMarkup(

        keyboard,

        resize_keyboard=True,

        is_persistent=True

    )