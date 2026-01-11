import sqlite3
import telebot
import knops

bot = telebot.TeleBot("8560978858:AAHQ9oKnHQ5KY0JG881qL1_qG1yDJRk8V_M")

conn = sqlite3.connect('students.db')
sql = conn.cursor()

sql.execute('CREATE TABLE IF NOT EXISTS users ('
            'user_id INTEGER'','
            'user_name TEXT, '
            'user_num TEXT)')

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    bot.send_message(user_id, 'Добро пожаловать!', reply_markup=telebot.types.ReplyKeyboardRemove())
    bot.send_message(user_id, 'Отправьте ваше имя', reply_markup=telebot.types.ReplyKeyboardRemove())
    bot.register_next_step_handler(message, set_name)


@bot.message_handler(content_types=['text'])
def set_name(message):
    user_name = message.text
    conn = sqlite3.connect('students.db')
    sql = conn.cursor()
    sql.execute(
        "INSERT INTO users (user_name) VALUES (?)",
        (user_name,)
    )
    conn.commit()

    bot.send_message(message.chat.id, "Имя сохранено ✅", reply_markup=telebot.types.ReplyKeyboardRemove())
    bot.send_message(message.chat.id, "Теперь отправьте номер", reply_markup=telebot.types.ReplyKeyboardRemove())
    bot.register_next_step_handler(message, set_num)


@bot.message_handler(content_types=['text'])
def set_num(message):
    user_name = message.text
    conn = sqlite3.connect('students.db')
    sql = conn.cursor()
    sql.execute(
        "INSERT INTO users (user_num) VALUES (?)",
        (user_name,)
    )
    conn.commit()

    bot.send_message(message.chat.id, "Номер сохранен ✅", reply_markup=telebot.types.ReplyKeyboardRemove())
    bot.send_message(message.chat.id, "Нажмите кнопку, чтобы отправить локацию 📍", reply_markup=knops.num_buttons())

    bot.register_next_step_handler(message, location)



@bot.message_handler(content_types=['location'])
def location(message):
    user_id = message.from_user.id

    bot.send_message(user_id,"Локация сохранена ✅",reply_markup=telebot.types.ReplyKeyboardRemove())
    bot.send_message(user_id, "Вы даете согласие на сохранение данных?")

    bot.register_next_step_handler(message, aprove_bd)

@bot.message_handler(content_types=['text'])
def aprove_bd(message):
    if message.text.lower() == "да":

        conn = sqlite3.connect('students.db')
        sql = conn.cursor()

        print(sql.execute('SELECT * FROM users;').fetchall())

bot.polling(none_stop=True)