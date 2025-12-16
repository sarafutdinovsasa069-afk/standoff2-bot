from aiogram import Bot, Dispatcher, executor, types
import os

TOKEN = os.getenv("TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start(msg: types.Message):
    await msg.answer("Заявка принята. Напишите сумму голды.")

executor.start_polling(dp)
