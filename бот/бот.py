
import telebot

TOKEN = '7847648432:AAGA13Ba6Mw_V2SOruaaN5uFe_hqV6JwEKw'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет! Это бот-обучалка.\nОстальное ты можешь дописать сам 😊")

@bot.message_handler(func=lambda message: True)
def answer(message):
    text = message.text.lower()

    if 'привет' in text:
        bot.send_message(message.chat.id, "Привет!")
    elif 'как дела' in text:
        bot.send_message(message.chat.id, "Отлично! А у тебя?")
    elif 'что ты умеешь' in text:
        bot.send_message(message.chat.id, "Я могу отвечать на простые вопросы!")
    elif 'как тебя зовут' in text:
        bot.send_message(message.chat.id, "Меня зовут Бот_09 🤖")
    else:
        bot.send_message(message.chat.id, "Извини, родной, но я тебя не понял 😅")


if __name__ == '__main__':
    bot.polling(none_stop=True)

