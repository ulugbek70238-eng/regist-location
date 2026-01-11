from telebot import types

def num_buttons():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    but1 = types.KeyboardButton('Отправь локацию', request_location=True)
    kb.add(but1)
    return kb