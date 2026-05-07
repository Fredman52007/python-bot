import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from datetime import datetime

from config import TOKEN, ADMIN_IDS
from filters import check_message

# Настройка логирования (важно для диплома)
logging.basicConfig(level=logging.INFO)

bot = Bot(token=TOKEN)
dp = Dispatcher()
scheduler = AsyncIOScheduler()

# --- ФУНКЦИИ МОДЕРАЦИИ ---

@dp.message(F.chat.type.in_({"group", "supergroup"}))
async def moderator_handler(message: types.Message):
    if check_message(message.text):
        try:
            await message.delete()
            await message.answer(f"@{message.from_user.username}, ваше сообщение удалено. Соблюдайте правила!")
        except Exception as e:
            logging.error(f"Ошибка при удалении: {e}")

# --- ФУНКЦИИ РАСПИСАНИЯ ---

async def send_scheduled_ad(chat_id: int, text: str):
    """Функция, которая будет вызываться таймером"""
    await bot.send_message(chat_id, text)

@dp.message(Command("schedule"))
async def set_schedule(message: types.Message):
    """Команда: /schedule [текст] [минуты]"""
    if message.from_user.id not in ADMIN_IDS:
        return

    args = message.text.split(maxsplit=2)
    if len(args) < 3:
        return await message.answer("Формат: /schedule [минуты] [текст]")

    minutes = int(args[1])
    text_to_send = args[2]
    chat_id = message.chat.id

    # Планируем задачу
    scheduler.add_job(send_scheduled_ad, "interval", minutes=minutes, args=[chat_id, text_to_send])
    await message.answer(f"Сообщение запланировано раз в {minutes} мин.")

async def main():
    scheduler.start()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())