Paste this into the code area:
import telebot
import os

# Bot token - you'll add this as environment variable in Render
BOT_TOKEN = os.environ.get('BOT_TOKEN')
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start_cmd(message):
    bot.reply_to(message,
        "Vista RSS Bot is online.\n"
        "Commands:\n"
        "/ping – Check if bot is alive\n"
        "/status – System status\n"
        "/download – Send the Vista Lists HTML file"
    )

@bot.message_handler(commands=['ping'])
def ping_cmd(message):
    bot.reply_to(message, "Pong. Bot is running.")

@bot.message_handler(commands=['status'])
def status_cmd(message):
    bot.reply_to(message,
        "System Status:\n"
        "- Bot: ACTIVE\n"
        "- Platform: Render Cloud\n"
        "- Reddit Engine: Not loaded\n"
        "- Rotation Engine: Not loaded"
    )

@bot.message_handler(commands=['download'])
def download_cmd(message):
    file_path = "vista-lists.html"
    if os.path.exists(file_path):
        with open(file_path, "rb") as f:
            bot.send_document(message.chat.id, f)
    else:
        bot.reply_to(message, "HTML file not found.")

print("Vista RSS Bot starting...")
bot.infinity_polling()
