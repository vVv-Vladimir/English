import config
import podborka
import quizzes
import openaiapi
import sqlite3
import re

import importlib

import speech_recognition as sr
from pydub import AudioSegment

from gtts import gTTS
import os   

import telebot
from telebot.types import LabeledPrice, ShippingOption
from telebot import types 


import time



import openai


from deep_translator import GoogleTranslator

import random
smiles = ['👻', '❤️‍🔥', '💫', '💬', '💭', '👁️', '👨‍🏫', '🦉', '🐅', '🕊️', '🍔', '🍩', '🚓', '⌛', '⛅', '✨', '🔮', '🪩', '🎮', '💎', '🎩', '💰', '🔑', '📱', '🎭', '🏆', '🕺', '💃', '🐎', '🦍', '🐆', '🐄', '🚀', '🎢', '✈️', '🛥️', '⛄', '👛', '👜', '🛍️', '👠', '🌚', '💸', '💡', '📺', '🎬', '🧮', '💻', '🖨️']
smilesendday = ['💫', '💤', '🌑', '🎆', '🎇']


bot = telebot.TeleBot(config.token)

translator = GoogleTranslator(source='ru', target='en')

limitday = 100 #Лимит отправленных сообщений до "завершить день"
TIME_WINDOW = 10 #18000 = 5 часов


def update_word_in_file(new_word):
    """Обновляет значение переменной WORD в файле openaiapi.py."""
    try:
        with open("openaiapi.py", "w") as f:
            f.write(f"OPENAI_API_KEY = \"{new_word}\"\n")
        importlib.reload(openaiapi)  # Перезагружаем модуль
        return True
    except Exception as e:
        print(f"Ошибка при обновлении файла: {e}")
        return False

# Обработчик команды для изменения apikeyopenai
@bot.message_handler(commands=['ai'])
def set_word(message):
    """Обработчик команды /ai <новое_слово>"""
    try:
        _, new_word = message.text.split(" ", 1)  # Разделяем команду
        if update_word_in_file(new_word):
            bot.reply_to(message, f"OPENAI_API_KEY успешно изменено на: {new_word}")
        else:
            bot.reply_to(message, "Не удалось изменить слово.")
    except ValueError:
        bot.reply_to(message, "langdock.com │ вставить новый ключ: \n /ai <новое_слово>")
    except Exception as e:
        bot.reply_to(message, f"Произошла ошибка: {e}")
        


@bot.message_handler(commands=['start'])
def start(message):
  global message_to_edit_userid
  global message_to_edit_tgid
  global message_to_edit_smile
  userid = message.from_user.id
  message_to_edit_userid = bot.send_message(message.chat.id, {userid})
  message_to_edit_tgid = bot.send_message(message.chat.id, 'Это Ваш Telegram ID! Сейчас я проверю наличие Вашего личного кабинета.')
  message_to_edit_smile = bot.send_message(message.chat.id, '🏛')
  time.sleep(3)
  db = sqlite3.connect('users.db')
  cur = db.cursor()
  cur.execute("""CREATE TABLE IF NOT EXISTS user (
       userid integer,
       allzapros integer,
       raiting integer,
       winquizz integer,
       propnumb integer,
       timelimit integer,
       act1 text,
       act2 text,
       act3 text,
       act4 text,
       act5 text,
       act6 text,
       act7 text,
       act8 text,
       act9 text,
       act10 text,
       act11 text,
       act12 text,
       act13 text,
       act14 text,
       act15 text,
       act16 text,
       act17 text,
       act18 text,
       act19 text,
       act20 text,
       act21 text,
       act22 text,
       act23 text,
       act24 text,
       act25 text,
       act26 text,
       act27 text,
       act28 text,
       act29 text,
       act30 text,
       act31 text,
       act32 text,
       act33 text,
       act34 text,
       act35 text,
       act36 text,
       act37 text,
       act38 text,
       act39 text,
       act40 text,
       act41 text,
       act42 text,
       act43 text,
       act44 text,
       act45 text,
       act46 text,
       act47 text,
       act48 text,
       act49 text,
       act50 text,
       act51 text,
       act52 text,
       act53 text,
       act54 text,
       act55 text,
       act56 text,
       act57 text,
       act58 text,
       act59 text,
       act60 text,
       act61 text,
       act62 text,
       act63 text,
       act64 text,
       act65 text,
       act66 text,
       act67 text,
       act68 text,
       act69 text,
       act70 text,
       act71 text,
       act72 text,
       act73 text,
       act74 text,
       act75 text,
       act76 text,
       act77 text,
       act78 text,
       act79 text,
       act80 text,
       act81 text,
       act82 text,
       act83 text,
       act84 text,
       act85 text,
       act86 text,
       act87 text,
       act88 text,
       act89 text,
       act90 text,
       act91 text,
       act92 text,
       act93 text,
       act94 text,
       act95 text,
       act96 text,
       act97 text,
       act98 text,
       act99 text,
       act100 text
    )""")
  db.commit()
  cur.close()
  db.close()

  db = sqlite3.connect('users.db')
  cur = db.cursor()
  cur.execute(f'SELECT userid FROM user WHERE userid = "{userid}"')
  if cur.fetchone() is None:
      cur.execute(f"INSERT INTO user VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", (userid, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0))
  db.commit()
  cur.close()
  db.close()

  mstart = types.InlineKeyboardMarkup(row_width=1)
  send = types.InlineKeyboardButton('НАЧАТЬ', callback_data='start')
  mstart.add(send)
  bot.edit_message_text(chat_id=message.chat.id, message_id=message_to_edit_smile.message_id, text= 'Всё супер, можно продолжить!', reply_markup=mstart)


#   userid = message.from_user.id
#   db = sqlite3.connect('users.db')
#   cur = db.cursor()
#    for aa in cur.execute(f'SELECT propnumb FROM user WHERE userid = "{userid}"'):
#        wlevel = aa[0]      
#    
#    for ax in cur.execute(f'SELECT winquizz FROM user WHERE userid = "{userid}"'):
#        Quizwin = ax[0]
#
#    if wlevel < 6:
#        level = config.level0
#    elif wlevel >= 6 and wlevel < 11:
#        level = config.level1
#    elif wlevel >= 11 and wlevel < 16:
#        level = config.level2
#    elif wlevel >= 16 and wlevel < 21:
#        level = config.level3
#    elif wlevel >= 21 and wlevel < 26:
#        level = config.level4
#    elif wlevel >= 26 and wlevel < 31:
#        level = config.level5
#    elif wlevel >= 31:
#        level = config.level6
#
#    if wlevel == 31:
#        db = sqlite3.connect('users.db')
#        cur = db.cursor()
#        cur.execute(f'UPDATE user SET raiting = raiting + 1 WHERE userid = "{userid}"')                        
#    for xx in cur.execute(f'SELECT raiting FROM user WHERE userid = "{userid}"'):
#        winrait = xx[0]  
#
#    db.commit()
#    cur.close()
#    db.close()
#    #Меню
#    EndDay = types.ReplyKeyboardMarkup(resize_keyboard=True)
#    Day = types.KeyboardButton("✨ Закончить день ✨")
#    Raiting = types.KeyboardButton(str(level) + str(winrait) +" │")
#    Qquizzes = types.KeyboardButton("🙋 Викторина │ "+ str(Quizwin) +" │ 🙋")
#    Podborka = types.KeyboardButton("🧢 Разговорные фразы 🧢")
#    Invite = types.KeyboardButton("🧡 Рекомендовать своим близким 🧡")
#    Donat = types.KeyboardButton('☕ Сказать: Спасибо! ☕')
#    EndDay.add(Raiting)
#    EndDay.add(Day)
#    EndDay.add(Qquizzes)
#    EndDay.add(Podborka)
#    EndDay.add(Invite)
#    EndDay.add(Donat)

#Кнопки предупреждения "закончить день"
YNbut = types.InlineKeyboardMarkup(row_width=1)  # Количество кнопок в строке
Yes = types.InlineKeyboardButton("🌇 Закончить день", callback_data='buttonYes')
No = types.InlineKeyboardButton("🏙️ Позже...", callback_data='buttonNo')
YNbut.add(Yes, No)  # Добавляем кнопки

#Кнопки спасибо
SPSbut = types.InlineKeyboardMarkup(row_width=1)
XTRbut = types.InlineKeyboardMarkup(row_width=1)
Sps1 = types.InlineKeyboardButton("☕ Спасибо в виде 100₽", callback_data='buttonSps1')
Sps2 = types.InlineKeyboardButton("☕ Спасибо в виде 500₽", callback_data='buttonSps2')
Sps3 = types.InlineKeyboardButton("☕ Спасибо в виде 1000₽", callback_data='buttonSps3')
Sps4 = types.InlineKeyboardButton("☕ Спасибо в виде 1500₽", callback_data='buttonSps4')
Sps5 = types.InlineKeyboardButton("☕ Спасибо в виде 2000₽", callback_data='buttonSps5')
Sps6 = types.InlineKeyboardButton("☕ Спасибо в виде 2500₽", callback_data='buttonSps6')
Sps7 = types.InlineKeyboardButton("☕ Спасибо в виде 5000₽", callback_data='buttonSps7')
SpsXtr1 = types.InlineKeyboardButton("💫 Спасибо в виде ⭐1 💫", callback_data='buttonXtr1')
SpsXtr2 = types.InlineKeyboardButton("💫 Спасибо в виде ⭐50 💫", callback_data='buttonXtr2')
SpsXtr3 = types.InlineKeyboardButton("💫 Спасибо в виде ⭐100 💫", callback_data='buttonXtr3')
SpsXtr4 = types.InlineKeyboardButton("💫 Спасибо в виде ⭐250 💫", callback_data='buttonXtr4')
SpsXtr5 = types.InlineKeyboardButton("✨ Спасибо в виде ⭐500 ✨", callback_data='buttonXtr5')
SpsXtr6 = types.InlineKeyboardButton("✨ Спасибо в виде ⭐1000 ✨", callback_data='buttonXtr6')
SpsXtr7 = types.InlineKeyboardButton("✨ Спасибо в виде ⭐2500 ✨", callback_data='buttonXtr7')
NoSps = types.InlineKeyboardButton("🏙️ Позже...", callback_data='buttonNoSps')
SPSbut.add(Sps1, Sps2, Sps3, Sps4, Sps5, Sps6, Sps7, NoSps)  # Добавляем кнопки
XTRbut.add(SpsXtr2, SpsXtr3, SpsXtr4, SpsXtr5, SpsXtr6, SpsXtr7, NoSps)  # Добавляем кнопки

SPSorXTR = types.InlineKeyboardMarkup(row_width=1)
zaRUB = types.InlineKeyboardButton("☕ Сказать спасибо 💸Рублями ☕", callback_data='buttonzaRUB')
zaXTR = types.InlineKeyboardButton("⭐ Сказать спасибо TG✨Stars ⭐", callback_data='buttonzaXTR')
SPSorXTR.add(zaRUB, zaXTR)

#Закончить день / попозже │ (написание сочинения), Обработчик "спасибо"
SPASI1 = types.LabeledPrice("Сказать спасибо и передать", 10100)
SPASI2 = types.LabeledPrice("Сказать спасибо и передать", 50100)
SPASI3 = types.LabeledPrice("Сказать спасибо и передать", 100100)
SPASI4 = types.LabeledPrice("Сказать спасибо и передать", 150100)
SPASI5 = types.LabeledPrice("Сказать спасибо и передать", 200100)
SPASI6 = types.LabeledPrice("Сказать спасибо и передать", 250100)
SPASI7 = types.LabeledPrice("Сказать спасибо и передать", 500100)

XTR1 = types.LabeledPrice("Сказать спасибо и передать", 1) #1 звёзд
XTR2 = types.LabeledPrice("Сказать спасибо и передать", 50) #50 звёзд
XTR3 = types.LabeledPrice("Сказать спасибо и передать", 100) #100 звёзд
XTR4 = types.LabeledPrice("Сказать спасибо и передать", 250) #250 звёзд
XTR5 = types.LabeledPrice("Сказать спасибо и передать", 500) #500 звёзд
XTR6 = types.LabeledPrice("Сказать спасибо и передать", 1000) #1000 звёзд
XTR7 = types.LabeledPrice("Сказать спасибо и передать", 2500) #2500 звёзд

@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    if call.data == 'start':
        bot.delete_message(call.message.chat.id, message_id=message_to_edit_userid.message_id)
        time.sleep(0.2)
        bot.delete_message(call.message.chat.id, message_id=message_to_edit_tgid.message_id)
        time.sleep(0.2)
        bot.delete_message(call.message.chat.id, message_id=message_to_edit_smile.message_id)
        time.sleep(1)
        bot.send_message(call.message.chat.id, {config.info1}, parse_mode='html')
        time.sleep(1)
        bot.send_message(call.message.chat.id, {config.info2}, parse_mode='html')
        time.sleep(1)
        bot.send_message(call.message.chat.id, {config.info3}, parse_mode='html')
        time.sleep(1)
        bot.send_message(call.message.chat.id, {config.info4}, parse_mode='html')



    if call.data == 'buttonYes':

        userid = call.from_user.id

        # подключение к OpenAI
        client = openai.OpenAI(
        base_url="https://api.langdock.com/openai/eu/v1",
        api_key=openaiapi.OPENAI_API_KEY
)


        current_time = time.time()
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor() 
        cursor.execute("UPDATE user SET timelimit = ? WHERE userid = ?", (current_time, userid))
        conn.commit()
        conn.close()

        bot.delete_message(call.message.chat.id, message_id=YNbut_message.message_id)
        bot.answer_callback_query(call.id, "👑 Отправлен запрос на генерацию сочинения!")  # Уведомление вверху экрана

        listloadsmiles = random.choice(smiles)
        loadsmile = bot.send_message(call.message.chat.id, listloadsmiles)


                
        act_texts = {}
        
        db = sqlite3.connect('users.db')
        cur = db.cursor()
        for x in range(1, 101):
            column_name = f'act{x}'
            for z in cur.execute(f'SELECT {column_name} FROM user WHERE userid = {userid}'):
                act_texts[column_name] = str(z[0]) if z[0] is not None else '' # Преобразуем в строку и обрабатываем Non
        db.commit()
        cur.close()
        db.close()
        # Создаем строку, объединяя все значения
        result_string = ''
        for i in range(1, 101):
            column_name = f'act{i}'
            result_string += act_texts.get(column_name, '')  # Используем .get() для безопасного извлечения
            if i < 100:
                result_string += ', '
        #print(result_string)
#        bot.send_message(call.message.chat.id, "Ты должен сделать обыкновенное, но не очень длинное сочинение за день используя следующие фразы: " + str(result_string) + " Важно, Пожалуйста, игнорируй цифру 0 и отправь ответом только сочинение.", parse_mode='html')
        finalendday = "Ты должен сделать обыкновенное, но не очень длинное сочинение, длинной не более 10 предложений, мой сегодняшний день, используя следующие фразы: " + str(result_string) + " Важно, Пожалуйста, игнорируй цифру 0 и отправь ответом только сочинение. Если среди фраз только 0, пожалуйста, вышли ответ:'😿 Вы должны ввести хотя бы одно событие!'"
        try:
            completion = client.chat.completions.create(
                model="gpt-4",  # Укажите нужную модель
                messages=[
                    {"role": "user", "content": finalendday}
                ]
            )
            endtextrus = completion.choices[0].message.content

            bot.delete_message(call.message.chat.id, message_id=loadsmile.message_id) #Удаление смайлика загрузки
            russoch = bot.send_message(call.message.chat.id, endtextrus) #Отправка сочинения на русском и переменная для тега ниже


        except Exception as e:
            print(f"Ошибка при обращении к OpenAI: {e}")
            bot.send_message(call.message.chat.id, "Произошла ошибка при обработке запроса. Пожалуйста, попробуйте позже.")


        db = sqlite3.connect('users.db')
        cur = db.cursor()
        cur.execute(f'UPDATE user SET propnumb == ? WHERE userid == {userid}', (1,))
        for i in range(1, 101):
            cur.execute(f'UPDATE user SET act{i} == ? WHERE userid == {userid}', (0,))
            db.commit()
        cur.close()
        db.close()
        db = sqlite3.connect('users.db')
        cur = db.cursor()        
        cur.execute(f'UPDATE user SET propnumb == ? WHERE userid == {userid}', (1,))
        cur.close()
        db.close()
            

            #Перевод сочинения и отправка голосового сообщения
        try:
            text_translation = translator.translate(endtextrus)
            listloadsmiles = random.choice(smiles)
            loadsmile = bot.send_message(call.message.chat.id, listloadsmiles)
            time.sleep(1.6)
            bot.delete_message(call.message.chat.id, message_id=loadsmile.message_id)
            time.sleep(0.15)
            bot.reply_to(russoch, f"<b>💬 В переводе на английский:</b> \n{text_translation} \n\n<b>🗣 Голосовое сообщение:</b>", parse_mode='html')
        except Exception as e:
            bot.send_message(call.message.chat.id, f"Произошла ошибка при переводе: {e}")
        try:                 
            listloadsmiles = random.choice(smiles)
            loadsmile = bot.send_message(call.message.chat.id, listloadsmiles)

            # Голосовое сообщение (отправленние перевода голосовым сообщением)
            # Создаем объект gTTS
            tts = gTTS(text=translator.translate(text_translation), lang='en')  # Укажите язык текста
            # Сохраняем голосовое сообщение во временный файл
            temp_file = f"translate_voice_{call.message.chat.id}_{call.message.message_id}.mp3"
            tts.save(temp_file)
            # Отправляем голосовое сообщение пользователю
            with open(temp_file, 'rb') as audio:
                db = sqlite3.connect('users.db')
                cur = db.cursor()
                for aa in cur.execute(f'SELECT propnumb FROM user WHERE userid = "{userid}"'):
                    wlevel = aa[0]      
            
                for ax in cur.execute(f'SELECT winquizz FROM user WHERE userid = "{userid}"'):
                    Quizwin = ax[0]
                if wlevel < 6:
                    level = config.level0
                elif wlevel >= 6 and wlevel < 11:
                    level = config.level1
                elif wlevel >= 11 and wlevel < 16:
                    level = config.level2
                elif wlevel >= 16 and wlevel < 21:
                    level = config.level3
                elif wlevel >= 21 and wlevel < 26:
                    level = config.level4
                elif wlevel >= 26 and wlevel < 31:
                    level = config.level5
                elif wlevel >= 31:
                    level = config.level6
                if wlevel == 31:
                    db = sqlite3.connect('users.db')
                    cur = db.cursor()
                    cur.execute(f'UPDATE user SET raiting = raiting + 1 WHERE userid = "{userid}"')                        
                for xx in cur.execute(f'SELECT raiting FROM user WHERE userid = "{userid}"'):
                    winrait = xx[0]  
                db.commit()
                cur.close()
                db.close()
                #Меню
                EndDay = types.ReplyKeyboardMarkup(resize_keyboard=True)
                Day = types.KeyboardButton("✨ Закончить день ✨")
                Raiting = types.KeyboardButton(str(level) + str(winrait) +" │")
                Qquizzes = types.KeyboardButton("🙋 Викторина │ "+ str(Quizwin) +" │ 🙋")
                Podborka = types.KeyboardButton("🧢 Разговорные фразы 🧢")
                Invite = types.KeyboardButton("🧡 Рекомендовать своим близким 🧡")
                Donat = types.KeyboardButton('☕ Сказать: Спасибо! ☕')
                EndDay.add(Raiting)
                EndDay.add(Day)
                EndDay.add(Qquizzes)
                EndDay.add(Podborka)
                EndDay.add(Invite)
                EndDay.add(Donat)
                bot.send_voice(call.message.chat.id, audio, reply_markup=EndDay)
                bot.delete_message(call.message.chat.id, message_id=loadsmile.message_id)
            # Удаляем временный файл
            os.remove(temp_file)
        except Exception as e:
            bot.send_message(call.message.chat.id, f"Произошла ошибка: {e}")



    #Обработка предложений "сказать спасибо"
    elif call.data == 'buttonzaRUB':
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=spsbut_message.message_id, text= '😻 Очень приятно! Какой будет ваша благодарность?', reply_markup=SPSbut)

    elif call.data == 'buttonzaXTR':
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=spsbut_message.message_id, text= '😻 Очень приятно! Какой будет ваша благодарность?', reply_markup=XTRbut)


    elif call.data == 'buttonSps1':
        bot.send_invoice(call.message.chat.id,
                            title='☕Сказать: "СПАСИБО!"☕',
                            description='Передать 101₽ в качестве благодарности.',
                            invoice_payload='invoice',
                            provider_token=config.yookassa,
                            currency='RUB',
                            photo_url=config.spasibo,
                            photo_width=777,
                            photo_height=200,
                            is_flexible=False,
                            prices=[SPASI1])
        


    elif call.data == 'buttonSps2':
        bot.send_invoice(call.message.chat.id,
                            title='☕Сказать: "СПАСИБО!"☕',
                            description='Передать 501₽ в качестве благодарности.',
                            invoice_payload='invoice',
                            provider_token=config.yookassa,
                            currency='RUB',
                            photo_url=config.spasibo,
                            photo_width=777,
                            photo_height=200,
                            is_flexible=False,
                            prices=[SPASI2])
    elif call.data == 'buttonSps3':
        bot.send_invoice(call.message.chat.id,
                            title='☕Сказать: "СПАСИБО!"☕',
                            description='Передать 1001₽ в качестве благодарности.',
                            invoice_payload='invoice',
                            provider_token=config.yookassa,
                            currency='RUB',
                            photo_url=config.spasibo,
                            photo_width=777,
                            photo_height=200,
                            is_flexible=False,
                            prices=[SPASI3])
    elif call.data == 'buttonSps4':
        bot.send_invoice(call.message.chat.id,
                            title='☕Сказать: "СПАСИБО!"☕',
                            description='Передать 1501₽ в качестве благодарности.',
                            invoice_payload='invoice',
                            provider_token=config.yookassa,
                            currency='RUB',
                            photo_url=config.spasibo,
                            photo_width=777,
                            photo_height=200,
                            is_flexible=False,
                            prices=[SPASI4])
    elif call.data == 'buttonSps5':
        bot.send_invoice(call.message.chat.id,
                            title='☕Сказать: "СПАСИБО!"☕',
                            description='Передать 2001₽ в качестве благодарности.',
                            invoice_payload='invoice',
                            provider_token=config.yookassa,
                            currency='RUB',
                            photo_url=config.spasibo,
                            photo_width=777,
                            photo_height=200,
                            is_flexible=False,
                            prices=[SPASI5])
    elif call.data == 'buttonSps6':
        bot.send_invoice(call.message.chat.id,
                            title='☕Сказать: "СПАСИБО!"☕',
                            description='Передать 2501₽ в качестве благодарности.',
                            invoice_payload='invoice',
                            provider_token=config.yookassa,
                            currency='RUB',
                            photo_url=config.spasibo,
                            photo_width=777,
                            photo_height=200,
                            is_flexible=False,
                            prices=[SPASI6])
    elif call.data == 'buttonSps7':
        bot.send_invoice(call.message.chat.id,
                            title='☕Сказать: "СПАСИБО!"☕',
                            description='Передать 5001₽ в качестве благодарности.',
                            invoice_payload='invoice',
                            provider_token=config.yookassa,
                            currency='RUB',
                            photo_url=config.spasibo,
                            photo_width=777,
                            photo_height=200,
                            is_flexible=False,
                            prices=[SPASI7])
        
    #за звёдзды:
    elif call.data == 'buttonXtr1':
        bot.send_invoice(call.message.chat.id,
                            title='☕Сказать: "СПАСИБО!"☕',
                            description='Передать ⭐1 в качестве благодарности.',
                            invoice_payload='invoice',
                            provider_token="",
                            currency='XTR',
                            photo_url=config.spasibo,
                            photo_width=777,
                            photo_height=200,
                            is_flexible=False,
                            prices=[XTR1])
    elif call.data == 'buttonXtr2':
        bot.send_invoice(call.message.chat.id,
                            title='☕Сказать: "СПАСИБО!"☕',
                            description='Передать ⭐50 в качестве благодарности.',
                            invoice_payload='invoice',
                            provider_token="",
                            currency='XTR',
                            photo_url=config.spasibo,
                            photo_width=777,
                            photo_height=200,
                            is_flexible=False,
                            prices=[XTR2])
    elif call.data == 'buttonXtr3':
        bot.send_invoice(call.message.chat.id,
                            title='☕Сказать: "СПАСИБО!"☕',
                            description='Передать ⭐100 в качестве благодарности.',
                            invoice_payload='invoice',
                            provider_token="",
                            currency='XTR',
                            photo_url=config.spasibo,
                            photo_width=777,
                            photo_height=200,
                            is_flexible=False,
                            prices=[XTR3])
    elif call.data == 'buttonXtr4':
        bot.send_invoice(call.message.chat.id,
                            title='☕Сказать: "СПАСИБО!"☕',
                            description='Передать ⭐250 в качестве благодарности.',
                            invoice_payload='invoice',
                            provider_token="",
                            currency='XTR',
                            photo_url=config.spasibo,
                            photo_width=777,
                            photo_height=200,
                            is_flexible=False,
                            prices=[XTR4])
    elif call.data == 'buttonXtr5':
        bot.send_invoice(call.message.chat.id,
                            title='☕Сказать: "СПАСИБО!"☕',
                            description='Передать ⭐500 в качестве благодарности.',
                            invoice_payload='invoice',
                            provider_token="",
                            currency='XTR',
                            photo_url=config.spasibo,
                            photo_width=777,
                            photo_height=200,
                            is_flexible=False,
                            prices=[XTR5])
    elif call.data == 'buttonXtr6':
        bot.send_invoice(call.message.chat.id,
                            title='☕Сказать: "СПАСИБО!"☕',
                            description='Передать ⭐1000 в качестве благодарности.',
                            invoice_payload='invoice',
                            provider_token="",
                            currency='XTR',
                            photo_url=config.spasibo,
                            photo_width=777,
                            photo_height=200,
                            is_flexible=False,
                            prices=[XTR6])
    elif call.data == 'buttonXtr7':
        bot.send_invoice(call.message.chat.id,
                            title='☕Сказать: "СПАСИБО!"☕',
                            description='Передать ⭐2500 в качестве благодарности.',
                            invoice_payload='invoice',
                            provider_token="",
                            currency='XTR',
                            photo_url=config.spasibo,
                            photo_width=777,
                            photo_height=200,
                            is_flexible=False,
                            prices=[XTR7])
    
        

    elif call.data == 'buttonNoSps':
        bot.delete_message(call.message.chat.id, message_id=spsbut_message.message_id)
        bot.answer_callback_query(call.id, "🎩 Вернёмся к этому позже.")
    elif call.data == 'buttonNo':
        bot.delete_message(call.message.chat.id, message_id=YNbut_message.message_id)
        bot.answer_callback_query(call.id, "🎩 Вернёмся к этому позже.")
        


#Лимит конца дня
def check_message_limit(userid):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute("SELECT timelimit FROM user WHERE userid = ?", (userid,))
    result = cursor.fetchone()
    conn.commit()
    conn.close()

    current_time = time.time()

    if result:
        timelimit = result[0]
        time_elapsed = current_time - timelimit

        if time_elapsed > TIME_WINDOW:
            # Прошло TIME_WINDOW секунд, можно отправлять сообщение
            return True  # Можно отправлять сообщение
        else:
            # Еще не прошло TIME_WINDOW секунд, отправка запрещена
            return False # Нельзя отправлять сообщение









#############################################################################################################################################################################
#Обработка входящего голосового сообщения:

def convert_ogg_to_wav(ogg_filepath, wav_filepath):
    """Преобразует .ogg файл в .wav."""
    try:
        audio = AudioSegment.from_ogg(ogg_filepath)
        audio.export(wav_filepath, format="wav")
        return True
    except Exception as e:
        print(f"Ошибка конвертации: {e}")
        return False

#Преобразовать аудиофайл (.wav) в текст
def speech_to_text(wav_filepath): 
    recognizer = sr.Recognizer()
    try:
        with sr.AudioFile(wav_filepath) as source:
            audio = recognizer.record(source)  # Читаем весь файл
        text = recognizer.recognize_google(audio, language="ru-RU") # Укажите нужный язык
        return text
    except sr.UnknownValueError:
        return "Не удалось распознать речь."
    except sr.RequestError as e:
        return f"Ошибка при запросе к сервису распознавания речи: {e}"
    except Exception as e:
        return f"Произошла ошибка: {e}"
    
#Поднять первую букву предолжения голосового
def capitalize_first_word(oneletter):
    if oneletter:
        return oneletter[0].upper() + oneletter[1:]
    return oneletter


#Обработка голосовых сообщений и отправка перевода
@bot.message_handler(content_types=['voice'])
def handle_voice(message):
    
    
    userid = message.from_user.id
    db = sqlite3.connect('users.db')
    cur = db.cursor()
    for an in cur.execute(f'SELECT propnumb FROM user WHERE userid = {userid}'):
       actnumb = an[0]
    db.commit()
    cur.close()
    db.close()
    if actnumb <= limitday: #Проверить лимит отправки сообщений до конца дня.
        listloadsmiles = random.choice(smiles)
        loadsmile = bot.send_message(message.chat.id, listloadsmiles)
        try:
            # 1. Получаем информацию о файле
            file_info = bot.get_file(message.voice.file_id)
            downloaded_file = bot.download_file(file_info.file_path)    
            # 2. Сохраняем .ogg файл
            ogg_filepath = f"voice_{message.chat.id}_{message.message_id}.ogg"  # Уникальное имя
            with open(ogg_filepath, 'wb') as new_file:
                new_file.write(downloaded_file) 
            # 3. Преобразуем в .wav
            wav_filepath = f"voice_{message.chat.id}_{message.message_id}.wav"
            if convert_ogg_to_wav(ogg_filepath, wav_filepath):
                # 4. Распознаем речь и переводим
                voice_in_text = speech_to_text(wav_filepath)
                voice_translation = translator.translate(voice_in_text)
                # 5. Отправка текста на повышение регистра первой буквы предложения и отправляем текст пользователю
                oneletter = voice_in_text
                capitalized_text = capitalize_first_word(oneletter)
                db = sqlite3.connect('users.db')
                cur = db.cursor()
                for aa in cur.execute(f'SELECT propnumb FROM user WHERE userid = "{userid}"'):
                    wlevel = aa[0]      
              
                for ax in cur.execute(f'SELECT winquizz FROM user WHERE userid = "{userid}"'):
                    Quizwin = ax[0]

                if wlevel < 6:
                    level = config.level0
                elif wlevel >= 6 and wlevel < 11:
                    level = config.level1
                elif wlevel >= 11 and wlevel < 16:
                    level = config.level2
                elif wlevel >= 16 and wlevel < 21:
                    level = config.level3
                elif wlevel >= 21 and wlevel < 26:
                    level = config.level4
                elif wlevel >= 26 and wlevel < 31:
                    level = config.level5
                elif wlevel >= 31:
                    level = config.level6

                if wlevel == 31:
                    db = sqlite3.connect('users.db')
                    cur = db.cursor()
                    cur.execute(f'UPDATE user SET raiting = raiting + 1 WHERE userid = "{userid}"')                        
                for xx in cur.execute(f'SELECT raiting FROM user WHERE userid = "{userid}"'):
                    winrait = xx[0]  

                db.commit()
                cur.close()
                db.close()
                #Меню
                EndDay = types.ReplyKeyboardMarkup(resize_keyboard=True)
                Day = types.KeyboardButton("✨ Закончить день ✨")
                Raiting = types.KeyboardButton(str(level) + str(winrait) +" │")
                Qquizzes = types.KeyboardButton("🙋 Викторина │ "+ str(Quizwin) +" │ 🙋")
                Podborka = types.KeyboardButton("🧢 Разговорные фразы 🧢")
                Invite = types.KeyboardButton("🧡 Рекомендовать своим близким 🧡")
                Donat = types.KeyboardButton('☕ Сказать: Спасибо! ☕')
                EndDay.add(Raiting)
                EndDay.add(Day)
                EndDay.add(Qquizzes)
                EndDay.add(Podborka)
                EndDay.add(Invite)
                EndDay.add(Donat)
                bot.reply_to(message, f"<b>🦻 Распознал ваши слова как:</b> \n{capitalized_text} \n\n<b>💬 В переводе на английский:</b> \n{voice_translation} \n\n<b>🗣 Голосовое сообщение:</b>", parse_mode='html', reply_markup=EndDay)
                bot.delete_message(message.chat.id, message_id=loadsmile.message_id)
                # 6. Удаляем временные файлы (опционально, но рекомендуется)
                os.remove(ogg_filepath)
                os.remove(wav_filepath)
            else:
                 bot.reply_to(message, "Не удалось конвертировать голосовое сообщение.")    
        except Exception as e:
            print(f"Произошла ошибка при обработке голосового сообщения: {e}")
            bot.reply_to(message, f"Произошла ошибка при обработке голосового сообщения: {e}")
        db = sqlite3.connect('users.db')
        cur = db.cursor()
        cur.execute(f'UPDATE user SET act{actnumb} == ? WHERE userid == {userid}', (capitalized_text,))
        db.commit()
        cur.execute(f'UPDATE user SET propnumb = propnumb + 1 WHERE userid == {userid}')
        cur.execute(f'UPDATE user SET allzapros = allzapros + 1 WHERE userid == {userid}')
        db.commit()
        cur.close()
        db.close()
        #print(capitalized_text)
#        bot.send_message(message.chat.id, "!!!Сообщение <u>[" + (capitalized_text) + "]</u> занесено в БД. \n\n!!!Здесь должен быть перевод сообщения и голосовое сообщение.", parse_mode='html')
        try:                 
            listloadsmiles = random.choice(smiles)
            loadsmile = bot.send_message(message.chat.id, listloadsmiles)

            # Голосовое сообщение (отправленние перевода голосовым сообщением)
            # Создаем объект gTTS
            tts = gTTS(text=translator.translate(voice_translation), lang='en')  # Укажите язык текста
            # Сохраняем голосовое сообщение во временный файл
            temp_file = f"translate_voice_{message.chat.id}_{message.message_id}.mp3"
            tts.save(temp_file)
            # Отправляем голосовое сообщение пользователю
            with open(temp_file, 'rb') as audio:
                bot.send_voice(message.chat.id, audio)
                bot.delete_message(message.chat.id, message_id=loadsmile.message_id)
            # Удаляем временный файл
            os.remove(temp_file)
        except Exception as e:
            False
    else:
        db = sqlite3.connect('users.db')
        cur = db.cursor()
        for aa in cur.execute(f'SELECT propnumb FROM user WHERE userid = "{userid}"'):
            wlevel = aa[0]      
        
        for ax in cur.execute(f'SELECT winquizz FROM user WHERE userid = "{userid}"'):
            Quizwin = ax[0]

        if wlevel < 6:
            level = config.level0
        elif wlevel >= 6 and wlevel < 11:
            level = config.level1
        elif wlevel >= 11 and wlevel < 16:
            level = config.level2
        elif wlevel >= 16 and wlevel < 21:
            level = config.level3
        elif wlevel >= 21 and wlevel < 26:
            level = config.level4
        elif wlevel >= 26 and wlevel < 31:
            level = config.level5
        elif wlevel >= 31:
            level = config.level6

        if wlevel == 31:
            db = sqlite3.connect('users.db')
            cur = db.cursor()
            cur.execute(f'UPDATE user SET raiting = raiting + 1 WHERE userid = "{userid}"')                        
        for xx in cur.execute(f'SELECT raiting FROM user WHERE userid = "{userid}"'):
            winrait = xx[0]  

        db.commit()
        cur.close()
        db.close()
        #Меню
        EndDay = types.ReplyKeyboardMarkup(resize_keyboard=True)
        Day = types.KeyboardButton("✨ Закончить день ✨")
        Raiting = types.KeyboardButton(str(level) + str(winrait) +" │")
        Qquizzes = types.KeyboardButton("🙋 Викторина │ "+ str(Quizwin) +" │ 🙋")
        Podborka = types.KeyboardButton("🧢 Разговорные фразы 🧢")
        Invite = types.KeyboardButton("🧡 Рекомендовать своим близким 🧡")
        Donat = types.KeyboardButton('☕ Сказать: Спасибо! ☕')
        EndDay.add(Raiting)
        EndDay.add(Day)
        EndDay.add(Qquizzes)
        EndDay.add(Podborka)
        EndDay.add(Invite)
        EndDay.add(Donat)
        bot.send_message(message.chat.id, "🙀Превышен лимит переводов за день. Необходимо ✨Закончить день✨", parse_mode='html', reply_markup=EndDay)



    

#############################################################################################################################################################################



#Обработчки "закончить день" и другого текста
@bot.message_handler(content_types = ['text'])
def ButtonEndDay(message):       
    if message.text.lower() == "✨ закончить день ✨":
        userid = message.from_user.id
        bot.delete_message(message.chat.id, message.message_id)



        if check_message_limit(userid):
            global YNbut_message
            listloadsmilesendday = random.choice(smilesendday)
            loadsmile = bot.send_message(message.chat.id, listloadsmilesendday)
            time.sleep(2.5)
            bot.delete_message(message.chat.id, message_id=loadsmile.message_id)
            time.sleep(0.15)
            YNbut_message = bot.send_message(message.chat.id, "Внимание! Завершая день, вы подтверждаете, что хотите сгенерировать сочинение на основе действий, описанных в этом чате. После этого функция завершения дня будет заблокирована на 5 часов. \n\n<b>Вы уверены, что хотите продолжить?</b>", parse_mode='html', reply_markup=YNbut)



        else:
            stop = bot.send_message(message.chat.id, '😿')
            time.sleep(2.5)
            bot.delete_message(message.chat.id, message_id=stop.message_id)
            time.sleep(0.15)
            bot.send_message(message.chat.id, "😿 Вы можете закончить день только один раз в 5 часов.")
            time.sleep(2)
            bot.send_message(message.chat.id, "😻 Продолжайте вести свой день!")


    elif re.match(r"🟨🟧🟧🟧🟧🟧 │ \d+ │", message.text.lower()) or re.match(r"✳️🟨🟧🟧🟧🟧 │ \d+ │", message.text.lower()) or re.match(r"✳️✳️🟨🟧🟧🟧 │ \d+ │", message.text.lower()) or re.match(r"✳️✳️✳️🟨🟧🟧 │ \d+ │", message.text.lower()) or re.match(r"✳️✳️✳️✳️🟨🟧 │ \d+ │", message.text.lower()) or re.match(r"✳️✳️✳️✳️✳️🟨 │ \d+ │", message.text.lower()) or re.match(r"✳️✳️✳️✳️✳️✳️ │ \d+ │", message.text.lower()):
        bot.delete_message(message.chat.id, message.message_id)
        bot.send_message(message.chat.id, config.levelinfo, parse_mode='html')

    elif re.match(r"🙋 викторина │ \d+ │ 🙋", message.text.lower()):
        bot.delete_message(message.chat.id, message.message_id)
        listloadsmiles = random.choice(smiles)
        loadsmile = bot.send_message(message.chat.id, listloadsmiles)
        time.sleep(1)
        bot.delete_message(message.chat.id, message_id=loadsmile.message_id)

        quiz = random.choice(quizzes.listquiz)  # Выбираем случайный вопрос
        sent_poll = bot.send_poll(message.chat.id,
                                  quiz["question"],
                                  quiz["options"],
                                  is_anonymous=False,
                                  type='quiz',
                                  correct_option_id=quiz["correct_option_id"],
                                  explanation=quiz["explanation"])
        # Сохраняем состояние викторины
        quiz_states[message.chat.id] = {"quiz": quiz, "message_id": sent_poll.message_id}


    elif message.text.lower() == '🧢 разговорные фразы 🧢':
        userid = message.from_user.id
        bot.delete_message(message.chat.id, message.message_id)
        listloadsmiles = random.choice(smiles)
        loadsmile = bot.send_message(message.chat.id, listloadsmiles)
        slangfraza = random.choice(podborka.listslang)
        time.sleep(1)
        bot.delete_message(message.chat.id, message_id=loadsmile.message_id)
        bot.send_message(message.chat.id, slangfraza, parse_mode='html')



    elif message.text.lower() == '☕ сказать: спасибо! ☕':
        global spsbut_message
        userid = message.from_user.id
        bot.delete_message(message.chat.id, message.message_id)
        spsbut_message = bot.send_message(message.chat.id, "😻 Каким образом хотите отблагодарить?", reply_markup=SPSorXTR)


    elif message.text.lower() == '🧡 рекомендовать своим близким 🧡':
        INVbut = types.InlineKeyboardMarkup()
        invite_button = types.InlineKeyboardButton(text="УЧИТЬ АНГЛИЙСКИЙ ПРОЩЕ!", url="https://t.me/ActionEnglishBot")
        INVbut.add(invite_button)
        userid = message.from_user.id
        bot.delete_message(message.chat.id, message.message_id)
        bot.send_message(message.chat.id, "🧡 Поддержите нас, расскажите о боте своим друзьям. \n\nМожно отправить им сообщение с удобной кнопкой для перехода:")
        bot.send_message(message.chat.id, config.invitetext, parse_mode='html', reply_markup=INVbut)



    else:
        userid = message.from_user.id
 
        db = sqlite3.connect('users.db')
        cur = db.cursor()
        for an in cur.execute(f'SELECT propnumb FROM user WHERE userid = {userid}'):
           actnumb = an[0]
        db.commit()
        cur.close()
        db.close()
        if actnumb <= limitday: #Проверить лимит отправки сообщений до конца дня.
            prop = message.text
            db = sqlite3.connect('users.db')
            cur = db.cursor()
            cur.execute(f'UPDATE user SET act{actnumb} == ? WHERE userid == {userid}', (prop,))
            db.commit()
            cur.execute(f'UPDATE user SET propnumb = propnumb + 1 WHERE userid == {userid}')
            cur.execute(f'UPDATE user SET allzapros = allzapros + 1 WHERE userid == {userid}')
            db.commit()
            cur.close()
            db.close()
            #print(prop)
#            bot.send_message(message.chat.id, "!!!Сообщение <u>[" + (prop) + "]</u> занесено в БД. \n\n!!!Здесь должен быть перевод сообщения и голосовое сообщение.", parse_mode='html')

            


            

            #Переводы текста:

            try:
                text_translation = translator.translate(message.text)
                listloadsmiles = random.choice(smiles)
                loadsmile = bot.send_message(message.chat.id, listloadsmiles)
                time.sleep(1.6)
                bot.delete_message(message.chat.id, message_id=loadsmile.message_id)
                time.sleep(0.15)


                bot.reply_to(message, f"<b>💬 В переводе на английский:</b> \n{text_translation} \n\n<b>🗣 Голосовое сообщение:</b>", parse_mode='html')
            except Exception as e:
                bot.send_message(message.chat.id, f"Произошла ошибка при переводе: {e}")


            try: 
                listloadsmiles = random.choice(smiles)
                loadsmile = bot.send_message(message.chat.id, listloadsmiles)

                # Голосовое сообщение (отправленние перевода голосовым сообщением)
                # Создаем объект gTTS
                tts = gTTS(text=translator.translate(message.text), lang='en')  # Укажите язык текста

                # Сохраняем голосовое сообщение во временный файл
                temp_file = f"translate_voice_{message.chat.id}_{message.message_id}.mp3"
                tts.save(temp_file)


                


                # Отправляем голосовое сообщение пользователю
                with open(temp_file, 'rb') as audio:
                    db = sqlite3.connect('users.db')
                    cur = db.cursor()

                    for aa in cur.execute(f'SELECT propnumb FROM user WHERE userid = "{userid}"'):
                        wlevel = aa[0]      
              
                    for ax in cur.execute(f'SELECT winquizz FROM user WHERE userid = "{userid}"'):
                        Quizwin = ax[0]

                    if wlevel < 6:
                        level = config.level0
                    elif wlevel >= 6 and wlevel < 11:
                        level = config.level1
                    elif wlevel >= 11 and wlevel < 16:
                        level = config.level2
                    elif wlevel >= 16 and wlevel < 21:
                        level = config.level3
                    elif wlevel >= 21 and wlevel < 26:
                        level = config.level4
                    elif wlevel >= 26 and wlevel < 31:
                        level = config.level5
                    elif wlevel >= 31:
                        level = config.level6

                    if wlevel == 31:
                        db = sqlite3.connect('users.db')
                        cur = db.cursor()
                        cur.execute(f'UPDATE user SET raiting = raiting + 1 WHERE userid = "{userid}"')                        
                    for xx in cur.execute(f'SELECT raiting FROM user WHERE userid = "{userid}"'):
                        winrait = xx[0]  

                    db.commit()
                    cur.close()
                    db.close()
                    #Меню
                    EndDay = types.ReplyKeyboardMarkup(resize_keyboard=True)
                    Day = types.KeyboardButton("✨ Закончить день ✨")
                    Raiting = types.KeyboardButton(str(level) + str(winrait) +" │")
                    Qquizzes = types.KeyboardButton("🙋 Викторина │ "+ str(Quizwin) +" │ 🙋")
                    Podborka = types.KeyboardButton("🧢 Разговорные фразы 🧢")
                    Invite = types.KeyboardButton("🧡 Рекомендовать своим близким 🧡")
                    Donat = types.KeyboardButton('☕ Сказать: Спасибо! ☕')
                    EndDay.add(Raiting)
                    EndDay.add(Day)
                    EndDay.add(Qquizzes)
                    EndDay.add(Podborka)
                    EndDay.add(Invite)
                    EndDay.add(Donat)
                    bot.send_voice(message.chat.id, audio, reply_markup=EndDay)
                    bot.delete_message(message.chat.id, message_id=loadsmile.message_id)
                # Удаляем временный файл
                os.remove(temp_file)

            except Exception as e:
                bot.send_message(message.chat.id, f"Произошла ошибка: {e}")



        else:
            db = sqlite3.connect('users.db')
            cur = db.cursor()
            for aa in cur.execute(f'SELECT propnumb FROM user WHERE userid = "{userid}"'):
                wlevel = aa[0]      
            
            for ax in cur.execute(f'SELECT winquizz FROM user WHERE userid = "{userid}"'):
                Quizwin = ax[0]

            if wlevel < 6:
                level = config.level0
            elif wlevel >= 6 and wlevel < 11:
                level = config.level1
            elif wlevel >= 11 and wlevel < 16:
                level = config.level2
            elif wlevel >= 16 and wlevel < 21:
                level = config.level3
            elif wlevel >= 21 and wlevel < 26:
                level = config.level4
            elif wlevel >= 26 and wlevel < 31:
                level = config.level5
            elif wlevel >= 31:
                level = config.level6

            if wlevel == 31:
                db = sqlite3.connect('users.db')
                cur = db.cursor()
                cur.execute(f'UPDATE user SET raiting = raiting + 1 WHERE userid = "{userid}"')                        
            for xx in cur.execute(f'SELECT raiting FROM user WHERE userid = "{userid}"'):
                winrait = xx[0]  

            db.commit()
            cur.close()
            db.close()
            #Меню
            EndDay = types.ReplyKeyboardMarkup(resize_keyboard=True)
            Day = types.KeyboardButton("✨ Закончить день ✨")
            Raiting = types.KeyboardButton(str(level) + str(winrait) +" │")
            Qquizzes = types.KeyboardButton("🙋 Викторина │ "+ str(Quizwin) +" │ 🙋")
            Podborka = types.KeyboardButton("🧢 Разговорные фразы 🧢")
            Invite = types.KeyboardButton("🧡 Рекомендовать своим близким 🧡")
            Donat = types.KeyboardButton('☕ Сказать: Спасибо! ☕')
            EndDay.add(Raiting)
            EndDay.add(Day)
            EndDay.add(Qquizzes)
            EndDay.add(Podborka)
            EndDay.add(Invite)
            EndDay.add(Donat)
            bot.send_message(message.chat.id, "🙀Превышен лимит переводов за день. Необходимо ✨Закончить день✨", reply_markup=EndDay, parse_mode='html')



@bot.pre_checkout_query_handler(func=lambda query: True)
def checkout(pre_checkout_query):
    bot.answer_pre_checkout_query(pre_checkout_query.id, ok=True,
                                  error_message="На стороне платёжных систем наблюдаются неполадки. Мы временно отключили возможность говорить спасибо!"
                                                "\n\n В любом случае, нам очень приятно!")
    

@bot.message_handler(content_types=['successful_payment'])
def got_payment(message):
    if message.successful_payment.total_amount > 0:
        bot.send_message(message.chat.id, '<b>🔥И Вам большое спасибо!</b>', message_effect_id="5159385139981059251", parse_mode='html')




# Обработчик ответов на викторину
# Словарь для хранения состояний викторин (quiz state) для каждого пользователя
quiz_states = {}  # {chat_id: {"quiz": quiz, "message_id": message_id}}

@bot.poll_answer_handler()
def handle_poll_answer(poll_answer):
    chat_id = poll_answer.user.id
    answer_id = poll_answer.option_ids[0] if poll_answer.option_ids else None # ID ответа
    # Получаем quiz state из словаря
    if chat_id in quiz_states:
        quiz_state = quiz_states[chat_id]
        quiz = quiz_state["quiz"]
        correct_option_id = quiz["correct_option_id"]

        if answer_id == correct_option_id:
            userid = poll_answer.user.id
            db = sqlite3.connect('users.db')
            cur = db.cursor()
            cur.execute(f'UPDATE user SET winquizz = winquizz + 1 WHERE userid = "{userid}"')
            for aa in cur.execute(f'SELECT propnumb FROM user WHERE userid = "{userid}"'):
                wlevel = aa[0]      
            
            for ax in cur.execute(f'SELECT winquizz FROM user WHERE userid = "{userid}"'):
                Quizwin = ax[0]

            if wlevel < 6:
                level = config.level0
            elif wlevel >= 6 and wlevel < 11:
                level = config.level1
            elif wlevel >= 11 and wlevel < 16:
                level = config.level2
            elif wlevel >= 16 and wlevel < 21:
                level = config.level3
            elif wlevel >= 21 and wlevel < 26:
                level = config.level4
            elif wlevel >= 26 and wlevel < 31:
                level = config.level5
            elif wlevel >= 31:
                level = config.level6

            if wlevel == 31:
                db = sqlite3.connect('users.db')
                cur = db.cursor()
                cur.execute(f'UPDATE user SET raiting = raiting + 1 WHERE userid = "{userid}"')                        
            for xx in cur.execute(f'SELECT raiting FROM user WHERE userid = "{userid}"'):
                winrait = xx[0]  

            db.commit()
            cur.close()
            db.close()
            #Меню
            EndDay = types.ReplyKeyboardMarkup(resize_keyboard=True)
            Day = types.KeyboardButton("✨ Закончить день ✨")
            Raiting = types.KeyboardButton(str(level) + str(winrait) +" │")
            Qquizzes = types.KeyboardButton("🙋 Викторина │ "+ str(Quizwin) +" │ 🙋")
            Podborka = types.KeyboardButton("🧢 Разговорные фразы 🧢")
            Invite = types.KeyboardButton("🧡 Рекомендовать своим близким 🧡")
            Donat = types.KeyboardButton('☕ Сказать: Спасибо! ☕')
            EndDay.add(Raiting)
            EndDay.add(Day)
            EndDay.add(Qquizzes)
            EndDay.add(Podborka)
            EndDay.add(Invite)
            EndDay.add(Donat)
            bot.send_message(chat_id, "Так держать!", reply_markup=EndDay, message_effect_id="5046509860389126442", parse_mode='html')

        else: None
            #bot.send_message(chat_id, "Неправильно.")

        # Удаляем quiz state после обработки ответа
        del quiz_states[chat_id]

bot.polling(none_stop=True, interval=0)
