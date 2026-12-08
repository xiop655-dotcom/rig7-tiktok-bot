import os
import telebot
import subprocess
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

def keep_alive():
    port = int(os.environ.get("PORT", 10000))
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Bot is running")
        def log_message(self, *a):
            pass
    HTTPServer(("0.0.0.0", port), H).serve_forever()

threading.Thread(target=keep_alive, daemon=True).start()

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
        subprocess.run(["yt-dlp","-o","video.mp4",url], timeout=90, check=True)
        with open("video.mp4","rb") as f:
            bot.send_video(m.chat.id, f)
        os.remove("video.mp4")
    except:
        bot.reply_to(m, "Try another link")
bot.polling()
