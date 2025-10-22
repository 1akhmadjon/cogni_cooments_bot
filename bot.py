from telegram import Update, ReplyKeyboardRemove
from telegram.ext import (
    Application, CommandHandler, MessageHandler, filters,
    ContextTypes, ConversationHandler, Updater
)

# --- Bosqichlar ---
GET_FEEDBACK = range(1)

# --- Admin ID (o'zingizning Telegram ID'ingizni yozing) ---
ADMIN_ID = 5836341412  # <-- shu joyni o'zgartiring

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Izoh (otziv) qoldirmoqchi bo‘lsangiz, bu yerga yozing.\n"
        "Xabaringiz *anonim tarzda* yuboriladi 👇",
        parse_mode="Markdown",
        reply_markup=ReplyKeyboardRemove()
    )
    return GET_FEEDBACK

async def get_feedback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    # Adminga yuboriladigan xabar
    message_to_admin = f"📩 *Yangi anonim izoh:*\n\n{text}"

    # Adminga yuborish
    await context.bot.send_message(chat_id=ADMIN_ID, text=message_to_admin, parse_mode="Markdown")

    await update.message.reply_text("✅ Izoh yuborildi! Rahmat 🙏")
    return ConversationHandler.END

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bekor qilindi.", reply_markup=ReplyKeyboardRemove())
    return ConversationHandler.END

def main():
    # Bot tokenini bu yerga yozing
    application = Application.builder().token("8265768777:AAFAs54dnQg_LbB9i6KCL1cBwqNRdpyWEGs").build()
    print("Bot started")
    updater = Updater(application, use_context=True)
    conv = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            GET_FEEDBACK: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_feedback)],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )

    application.add_handler(conv)
    application.run_polling()

if __name__ == "__main__":
    main()
