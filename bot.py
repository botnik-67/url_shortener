import telebot
import socket
import urllib3.util.connection as urllib3_cn
import requests

def allowed_gai_family():
    return socket.AF_INET

urllib3_cn.allowed_gai_family = allowed_gai_family

telebot.apihelper.proxy = {'https': 'http://127.0.0.1:10809'}

TOKEN = "8993494616:AAEH7ihZfqPvWXqT_SRG_oruRjWcw-T3oBI"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id, 'Привет! Я бот-сокращатель ссылок. Отправь мне ссылку, а я сделаю её короткой')

@bot.message_handler(content_types=['text'])
def handle_text(message):
    target_url = message.text

    if not target_url.startswith("http"):
        bot.reply_to(message, "Пожалуйста, отправь корректную ссылку, начинающуюся с http:// или https://")
        return
    try:
        response = requests.post("http://127.0.0.1:8000/urls", json={"original_url":target_url})

        if response.status_code == 200:
            data = response.json()
            code = data.get("short_code")
            short_url = f"http://127.0.0.1:8000/{code}"
            bot.reply_to(message, f"Готово! Вот твоя короткая ссылка:\n{short_url}")
        else:
            bot.reply_to(message, "Сервер вернул ошибку при создании короткой ссылки.")
    except requests.exceptions.ConnectionError:
        bot.reply_to(message, "Не удалось подключиться к FastAPI серверу. Убедись, что он запущен на 127.0.0.1:8000!")


print('Бот успешно запущен и ждет сообщения...')

bot.infinity_polling()

