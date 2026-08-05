from telegram import ReplyKeyboardMarkup


def keyboard_kategori(kategori_list):

    keyboard = []

    row = []

    for item in kategori_list:

        tombol = f"{item['emoji']} {item['kategori']}"

        row.append(tombol)

        if len(row) == 2:

            keyboard.append(row)

            row = []

    if row:

        keyboard.append(row)

    keyboard.append(["❌ Batal"])

    return ReplyKeyboardMarkup(

        keyboard,

        resize_keyboard=True,

        one_time_keyboard=True

    )