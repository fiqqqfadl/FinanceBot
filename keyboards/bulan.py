from telegram import (
    KeyboardButton,
    ReplyKeyboardMarkup
)


def keyboard_bulan(data):

    keyboard = []

    for item in data:

        keyboard.append([
            KeyboardButton(f"📅 {item['label']}")
        ])

    keyboard.append([
        KeyboardButton("❌ Batal")
    ])

    return ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True
    )
