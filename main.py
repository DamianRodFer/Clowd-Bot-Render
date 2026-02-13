import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler
from flask import Flask
from threading import Thread

BOT_TOKEN = os.environ["BOT_TOKEN"]

app = Flask(__name__)

@app.route("/")
def home():
    return "OK"

def run_web():
    app.run(host="0.0.0.0", port=10000)

def start(update: Update, context):
    update.message.reply_text("Bot vivo 🚀")

def run_bot():
    app_bot = ApplicationBuilder().token(BOT_TOKEN).build()
    app_bot.add_handler(CommandHandler("start", start))
    app_bot.run_polling()

Thread(target=run_web).start()
run_bot()