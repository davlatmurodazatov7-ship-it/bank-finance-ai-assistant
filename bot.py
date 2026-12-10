import os
import httpx
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

load_dotenv()
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
API_BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000").rstrip("/")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Assalomu alaykum! Bank & Finance AI Assistant botiga xush kelibsiz.\n"
        "Savolingizni o‘zbek, rus yoki ingliz tilida yuboring.\n"
        "Maxfiy karta ma’lumotlari, PIN, CVV va SMS-kodlarni yubormang."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Men bank va moliya mavzularini tushuntirishga yordam beraman. "
        "Kredit va depozit hisob-kitoblari hozircha veb-platformada mavjud."
    )

def detect_language(text: str) -> str:
    # Simple heuristic for a starter project; production should use robust language detection.
    if any(ch in text.lower() for ch in ["что", "банк", "кредит", "вклад", "деньги"]):
        return "ru"
    if any("а" <= ch.lower() <= "я" for ch in text):
        return "ru"
    return "uz"

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message.text or ""
    try:
        async with httpx.AsyncClient(timeout=45) as client:
            response = await client.post(
                f"{API_BASE_URL}/api/chat",
                json={"message": message, "language": detect_language(message)},
            )
            data = response.json()
            if response.is_success:
                answer = data.get("answer", "Javob topilmadi.")
            else:
                answer = data.get("detail", "AI xizmati hozircha mavjud emas.")
    except Exception:
        answer = "Server bilan bog‘lanib bo‘lmadi. Keyinroq urinib ko‘ring."
    await update.message.reply_text(answer[:4000])

def main():
    if not TOKEN:
        raise SystemExit("TELEGRAM_BOT_TOKEN .env faylida ko‘rsatilmagan.")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()

if __name__ == "__main__":
    main()
