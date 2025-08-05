from loader import bot,translator
from telebot import types
from googletrans import LANGUAGES,LANGCODES
from keyboard import show_start_kb,show_languages_kb,delete_translation
from functions import add_user,add_translation,get_user_translation,delete_user_translation

bot.set_my_commands([
    types.BotCommand("/start", "🔁 restart the bot"),
    types.BotCommand("/help", "📖 help information")])

@bot.message_handler(commands=['start'])
def handle_start(message:types.Message):
    chat_id=message.chat.id
    add_user(chat_id,message.from_user.username)
    username=message.from_user.username
    bot.send_message(chat_id,f'Hello,{username}. I am a translator bot!',reply_markup=show_start_kb())

@bot.message_handler(commands=['help'])
def handle_help(message:types.Message):
    chat_id=message.chat.id
    bot.send_message(chat_id,'<b>Available commands:</b>\n<b>translation</b>-translation of a word or text\n<b>history of translations</b>-shows history of translations')

@bot.message_handler(func=lambda msg:msg.text=='translation')
def start_translation(message:types.Message):
    chat_id=message.chat.id
    bot.send_message(chat_id,'Please,select a language you want to translate from',reply_markup=show_languages_kb())
    bot.register_next_step_handler(message,language_from)

def language_from(message:types.Message):
    chat_id=message.chat.id
    language_from=message.text
    bot.send_message(chat_id,'Please,select a language you want to translate into',reply_markup=show_languages_kb())
    bot.register_next_step_handler(message,language_to,language_from)

def language_to(message:types.Message,language_from):
    chat_id=message.chat.id
    language_to=message.text
    bot.send_message(chat_id, 'Please,write a word or text you want to translate',reply_markup=types.ReplyKeyboardRemove())
    bot.register_next_step_handler(message,translation,language_from,language_to)

def translation(message:types.Message,language_from,language_to):
    chat_id = message.chat.id
    lang_from=LANGCODES[language_from]
    lang_to=LANGCODES[language_to]
    translated_text=translator.translate(message.text,lang_to,lang_from).text
    add_translation(lang_from,lang_to,message.text,translated_text,chat_id)
    msg=f'<b>From:</b> {language_from}\n<b>To:</b> {language_to}\n<b>Original text:</b> {message.text}\n<b>Translated text:</b> {translated_text}'

    bot.send_message(chat_id,msg)

@bot.message_handler(func=lambda msg:msg.text=='history of translations')
def get_user_history(message:types.Message):
    chat_id=message.chat.id
    translations=get_user_translation(chat_id)
    if not translations:
        bot.send_message(chat_id, "You don't have any translations yet")
        return
    for id,lang_from,lang_to,original,translated,_user_id in translations:
        msg = f'<b>№:</b> {id}<b>\nFrom:</b> {lang_from}\n<b>To:</b> {lang_to}\n<b>Original text:</b> {message.text}\n<b>Translated text:</b> {translated}'
        bot.send_message(chat_id,msg,reply_markup=delete_translation(id))

@bot.callback_query_handler(func=lambda call:call.data.startswith('delete'))
def delete_translations(call):
    chat_id=call.message.chat.id
    translation_id=int(call.data.split(':')[1])
    delete_user_translation(translation_id)
    bot.delete_message(chat_id,call.message.message_id)
















