import sqlite3
from itertools import count

from aiogram import types, bot
from aiogram.dispatcher.filters.builtin import CommandStart

from data.config import ADMINS
from loader import dp, bot, db


@dp.message_handler(CommandStart())
async def bot_start(message: types.Message):
    name =  message.from_user.full_name
    #Foydalanuvchi bazaga qoshiladi
    try:
        db.add_user(id=message.from_user.id,
                    name=name)
    except sqlite3.IntegrityError as err:
        await bot.send_message(chat_id=ADMINS[0], text=err)

    await message.answer("Xush kelibsiz")
    #Adminga xabar beramiz
    count = db.count_users()[0]
    msg = f"{message.from_user.full_name} bazaga qo'shildi. \nBazada {count} ta foydaluvchi bor."
    await bot.send_message(chat_id=ADMINS[0], text=msg)

