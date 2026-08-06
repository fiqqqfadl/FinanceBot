from telegram.ext import (
    Application,
    CommandHandler,
    ConversationHandler,
    MessageHandler,
    filters,
)

from config import (
    BOT_TOKEN,
    PORT,
    WEBHOOK_URL,
    WEBHOOK_SECRET,
)

from handlers.start import start

from handlers.menu import (
    menu,
    dashboard,
    pilih_bulan,
    pengaturan,
)

from handlers.tagihan import (
    tagihan,
    pilih_bulan_tagihan,
)

from handlers.transaksi import (
    pilih_kategori,
    input_nominal,
    input_nominal_foto,
    input_keterangan,
)

from states import (
    PILIH_BULAN,
    PILIH_BULAN_TAGIHAN,
    PILIH_KATEGORI,
    INPUT_NOMINAL,
    INPUT_KETERANGAN,
)


def main():

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(
        CommandHandler(
            "start",
            start
        )
    )

    conversation = ConversationHandler(

        allow_reentry=True,

        entry_points=[

            MessageHandler(
                filters.Regex("^➖ Pengeluaran$"),
                menu
            ),

            MessageHandler(
                filters.Regex("^➕ Pemasukan$"),
                menu
            ),

            MessageHandler(
                filters.Regex("^📊 Dashboard$"),
                dashboard
            ),

            MessageHandler(
                filters.Regex("^🏠 Tagihan$"),
                tagihan
            ),

        ],

        states={

            PILIH_BULAN_TAGIHAN: [

                MessageHandler(
                    filters.TEXT & ~filters.COMMAND,
                    pilih_bulan_tagihan
                )

            ],

            PILIH_BULAN: [

                MessageHandler(
                    filters.TEXT & ~filters.COMMAND,
                    pilih_bulan
                )

            ],

            PILIH_KATEGORI: [

                MessageHandler(
                    filters.TEXT & ~filters.COMMAND,
                    pilih_kategori
                )

            ],

            INPUT_NOMINAL: [

                MessageHandler(
                    filters.PHOTO,
                    input_nominal_foto
                ),

                MessageHandler(
                    filters.TEXT & ~filters.COMMAND,
                    input_nominal
                )

            ],

            INPUT_KETERANGAN: [

                MessageHandler(
                    filters.TEXT & ~filters.COMMAND,
                    input_keterangan
                )

            ],

        },

        fallbacks=[],

    )

    app.add_handler(conversation)

    app.add_handler(

        MessageHandler(
            filters.Regex("^⚙️ Pengaturan$"),
            pengaturan
        )

    )

    print("=" * 40)
    print("FinanceBot Running...")
    print("=" * 40)

    if WEBHOOK_URL:

        print("Mode : WEBHOOK")
        print(f"URL : {WEBHOOK_URL}")

        app.run_webhook(
            listen="0.0.0.0",
            port=PORT,
            url_path=WEBHOOK_SECRET,
            webhook_url=f"{WEBHOOK_URL}/{WEBHOOK_SECRET}",
        )

    else:

        print("Mode : POLLING")

        app.run_polling()


if __name__ == "__main__":
    main()
