from google import genai
import telebot

# AI API KEYNI KIRITING
AI_API_KEY="AIzaSyBRIJ6alI4P_0wwlweVQrFp0r8ZndQhMRM"

# BOT TOKENNI KIRITING
BOT_TOKEN="8384395199:AAESLa0oCu0tIcRkYTug7_EKrLnbXjIP9Ig"

client = genai.Client(api_key=AI_API_KEY)
bot = telebot.TeleBot(BOT_TOKEN)

# START BOSILGANDA
@bot.message_handler(commands=['start'])
def start_message(message):

    
    bot.reply_to(message, "salom, universalx AI botiga hush kelibsiz!")


# HAR QANDAY MESSAGE KELGANDA
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=message.text
        )

        if response.text:
            text = response.text.strip()
        else:
            text = "Javob topilmadi."

        bot.reply_to(message, text)

    # XATOLIK YUZ BERGANDA
    except Exception as e:
        bot.reply_to(message, f"xatolik yuz berdi: {e}")

print("Bot ishlavotdi!")

# BOTNI ISHGA TUSHIRISH
bot.polling(none_stop=True)