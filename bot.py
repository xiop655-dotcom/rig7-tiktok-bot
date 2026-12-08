import telebot, requests, os
TOKEN=os.environ.get("TOKEN")
bot=telebot.TeleBot(TOKEN)
@bot.message_handler(commands=['start'])
def s(m):
    bot.reply_to(m, "Send TikTok link")
@bot.message_handler(func=lambda m: True)
def d(m):
    url=m.text.strip()
    if "tiktok.com" not in url:
        bot.reply_to(m, "Send TikTok link only"); return
    bot.reply_to(m, "Downloading...")
    try:
        r=requests.get("https://www.tikwm.com/api/?url="+url, timeout=30).json()
        v=r["data"]["play"]
        bot.send_video(m.chat.id, v)
    except:
        bot.reply_to(m, "Try another link")
bot.polling()