import os
import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters

TOKEN = os.environ.get("TOKEN")

# الروابط
WHATSAPP_LINK = "https://wa.me/201288533316"
FACEBOOK_LINK = "https://www.facebook.com/share/17CdvJRjE6/"
TIKTOK_LINK = "https://www.tiktok.com/@hassuin2006326m"

# رسايل ترحيب عشوائية
WELCOME_MESSAGES = [
    "🔥 أهلاً بيك في برنامج حسين الإعلامي!\nاستعد لقصص حقيقية تهز المشاعر 🎙️",
    "🎬 نورت برنامج حسين!\nهنا بنحكي قصص واقعية بأسلوب سينمائي مختلف.",
    "💡 مرحبًا بيك!\nلو عندك قصة تستاهل تتقال… ابعتها وحسين يوصل صوتك."
]

# وصف من أنا
ABOUT_TEXT = """
🎙️ من أنا؟

أنا حسين أحمد – إعلامي وصانع محتوى من المنيا.
بحب أحكي القصص الواقعية بأسلوب مشوق وسينمائي
وهدفي إني أوصل صوت الناس وقصصهم للعالم.

لو عندك قصة تستاهل تتقال… ابعتها وأنا أوعدك إنها توصل 🔥
"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎬 أحدث الحلقات", callback_data="latest")],
        [InlineKeyboardButton("📩 ابعت قصتك", callback_data="submit")],
        [InlineKeyboardButton("🎙️ من أنا", callback_data="about")],
        [InlineKeyboardButton("📱 تواصل معي", callback_data="contact")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    welcome_message = random.choice(WELCOME_MESSAGES)
    await update.message.reply_text(welcome_message, reply_markup=reply_markup)

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "latest":
        keyboard = [[InlineKeyboardButton("مشاهدة على تيك توك 🎵", url=TIKTOK_LINK)]]
        await query.edit_message_text("اضغط الزر لمشاهدة أحدث الحلقات 🔥", reply_markup=InlineKeyboardMarkup(keyboard))

    elif query.data == "submit":
        await query.edit_message_text("اكتب قصتك في رسالة واحدة وهتوصلني مباشرة 🔥")

    elif query.data == "about":
        await query.edit_message_text(ABOUT_TEXT)

    elif query.data == "contact":
        keyboard = [
            [InlineKeyboardButton("واتساب 📱", url=WHATSAPP_LINK)],
            [InlineKeyboardButton("فيسبوك 🔵", url=FACEBOOK_LINK)],
            [InlineKeyboardButton("تيك توك 🎵", url=TIKTOK_LINK)],
        ]
        await query.edit_message_text("اختر وسيلة التواصل 👇", reply_markup=InlineKeyboardMarkup(keyboard))

async def handle_story(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔥 تم استلام قصتك بنجاح! شكراً لثقتك 🙌")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))
app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_story))

app.run_polling()
