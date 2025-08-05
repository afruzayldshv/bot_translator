from dotenv import load_dotenv
load_dotenv()
import os
from telebot import TeleBot
from googletrans import Translator
bot=TeleBot(token=os.getenv('bot_token'),parse_mode='HTML')
translator=Translator()
