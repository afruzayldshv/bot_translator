from telebot.types import ReplyKeyboardMarkup,KeyboardButton,InlineKeyboardButton,InlineKeyboardMarkup
from googletrans import LANGUAGES

def show_start_kb():
    kb=ReplyKeyboardMarkup(resize_keyboard=True)
    kb.row(
        KeyboardButton(text='translation'),
        KeyboardButton(text='history of translations')
    )
    return kb

def show_languages_kb():
    kb=ReplyKeyboardMarkup(resize_keyboard=True)
    buttons=[]
    for language in LANGUAGES.values():
        buttons.append(KeyboardButton(text=language))
    kb.add(*buttons)
    return kb

def delete_translation(translation_id):
    kb=InlineKeyboardMarkup()
    kb.add(InlineKeyboardButton(text='delete',callback_data=f'delete:{translation_id}'))
    return kb
