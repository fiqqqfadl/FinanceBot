from telegram import (
    ReplyKeyboardMarkup
)


def keyboard_bulan(data):

    keyboard = []

    baris = []

    for item in data:

        baris.append(
            f"📅 {item['label']}"
        )

        if len(baris) == 2:

            keyboard.append(baris)

            baris = []

    if baris:

        keyboard.append(baris)

    keyboard.append(
        ["❌ Batal"]
    )

    return ReplyKeyboardMarkup(

        keyboard,

        resize_keyboard=True,

        is_persistent=True

    )
