import logging
from aiogram import Bot, Dispatcher, types
from aiogram.types import ParseMode

API_TOKEN = '8002191671:AAG0V_ipXC8eEIY3ATmee1dLITIuQWyLixI'

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def send_welcome(message: types.Message):
    await message.reply("Здорова, брат! Я бот. Как сам?")

if __name__ == '__main__':
    from aiogram import executor
    executor.start_polling(dp, skip_updates=True)