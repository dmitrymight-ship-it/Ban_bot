import telebot
from config import TOKEN
from sp import QUOTE
from random import choice
bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, """\
Здравствуй, я Bot_Ban.
Я создан для того чтобы банить людей, если они нарушили правила.С помощью команды /quote ты сможешь прочитать цитаты по поводу правил\
""")


@bot.message_handler(commands=['ban'])
def ban_user(message):
    if message.reply_to_message:
        chat_id = message.chat.id
        user_id = message.reply_to_message.from_user.id
        user_status = bot.get_chat_member(chat_id, user_id).status
        if user_status == 'administrator' or user_status == 'creator':
            bot.reply_to(message, "Невозможно забанить администратора.")
        else:
            bot.ban_chat_member(chat_id, user_id)
            bot.reply_to(message, f"Пользователь @{message.reply_to_message.from_user.username} был забанен.")
    else:
        bot.reply_to(message, "Эта команда должна быть использована в ответ на сообщение пользователя, которого вы хотите забанить.")


@bot.message_handler(commands=['quote'])
def quote_handler(message):
    res = choice(QUOTE)
    bot.reply_to(message, res)


bot.infinity_polling(none_stop=True)
