from telegram import ReplyKeyboardMarkup


def keyboard_main():

    keyboard = [

        ["➖ Pengeluaran", "➕ Pemasukan"],

        ["📊 Dashboard", "🏠 Tagihan"],

        ["⚙️ Pengaturan"]

    ]

    return ReplyKeyboardMarkup(

        keyboard,

        resize_keyboard=True,

        is_persistent=True

    )
