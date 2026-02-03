import telebot
import os
BOT_TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)


@bot.message_handler(commands=['start'])
def start(message):
    chat_id = message.chat.id

    # TEXT
    bot.send_message(
        chat_id,
        "👋 Welcome!\n\n"
        "📌 Yahan hamara official content available hai.\n"
        "⚠️ Ye sirf information & media sharing ke liye hai."
    )

    # ================= IMAGES =================
    images = [
        "image1.jpeg",
        "image2.jpeg",
        "image3.jpeg",
        "image4.jpeg",
        "image5.jpeg"
    ]

    for img in images:
        if os.path.exists(img):
            try:
                with open(img, "rb") as f:
                    bot.send_photo(chat_id, f)
            except:
                pass

    # ================= VIDEO =================
    if os.path.exists("video.mp4"):
        try:
            with open("video.mp4", "rb") as v:
                bot.send_document(
                    chat_id,
                    v,
                    caption=(
                        "➡️➡️ HOW TO USE PANEL ⬅️⬅️\n"
                        "⚠️ BS Store Classic Panel – Now Launched 🔥\n"
                        "🎁 Powered by Sumit 🔥\n"
                        "✅ Only Winning | No Loss 🦁"
                    )
                )
        except:
            pass

    # ================= AUDIO =================
    if os.path.exists("audio.mp3"):
        try:
            with open("audio.mp3", "rb") as a:
                bot.send_audio(
                    chat_id,
                    a,
                    caption="🔊 IMPORTANT… VOICE NOTE JARUR SUNO BRO 😎🔥"
                )
        except:
            pass

    if os.path.exists("audio1.mp3"):
        try:
            with open("audio1.mp3", "rb") as a1:
                bot.send_audio(
                    chat_id,
                    a1,
                    caption="❌ IMPORTANT AUDIO ❌ BRO JARUR SUNO 🔥"
                )
        except:
            pass

    # ================= APK =================
    apk_name = "BS_STORE_NUMBER_PANEL.apk"

    if os.path.exists(apk_name):
        try:
            with open(apk_name, "rb") as apk:
                bot.send_document(
                    chat_id,
                    apk,
                    caption=(
                        "📲 BS Store Classic by Sumit 🔥\n\n"
                        "✅ Only Winning | No Loss 🦁\n"
                        "🚫 All Previous versions are now UNACTIVE & EXPIRED"
                    )
                )
        except Exception as e:
            bot.send_message(chat_id, f"⚠️ APK error: {e}")
    else:
        bot.send_message(chat_id, "❌ APK file not found")

    # ================= LINKS =================
    bot.send_message(
        chat_id,
        "🔗 Official Channel:\n"
        "https://t.me/c/2999502397/16037\n\n"
        "😀 PREMIUM LINK\n"
        "ALWAYS BACK TO BACK NUMBER SHOTS ✔️"
    )


@bot.message_handler(func=lambda m: True)
def reply(message):
    bot.send_message(
        message.chat.id,
        "ℹ️ Content ke liye /start use karein."
    )


bot.infinity_polling()
