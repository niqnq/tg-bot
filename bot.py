import telebot

bot = telebot.TeleBot("YOUR_TOKEN_HERE")

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Отправь два числа через пробел, я посчитаю % разницы.")

@bot.message_handler(func=lambda msg: True)
def calc(message):
    try:
        nums = message.text.replace(',', '.').split()
        if len(nums) != 2:
            bot.reply_to(message, "Нужно два числа, например: 0.24 0.21")
            return
        a, b = map(float, nums)
        q = (a - b) / b * 100
        bot.reply_to(message, f"Разница: {q:.2f}%")
    except:
        bot.reply_to(message, "Ошибка: введи два числа.")

bot.polling()