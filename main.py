import asyncio
import os
from datetime import datetime

from aiogram import Bot, Dispatcher, Router
from aiogram.filters import Command
from aiogram.types import Message
from dotenv import load_dotenv


load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

OWNERS_ID = os.getenv('OWNERS_ID').split(',')

router = Router()


@router.message(Command("poll"))
async def send_attendance_poll(message: Message, bot: Bot) -> None:
    print(message.from_user.id)
    print(OWNERS_ID)
    if str(message.from_user.id) not in OWNERS_ID:
        await message.reply("У вас нет доступа к этой команде.")
        return

    current_date = datetime.now().strftime("%d.%m.%Y")

    await bot.send_poll(
        chat_id=message.chat.id,
        description=current_date,
        question=(
            f"В каком формате "
            "будете присутствовать на занятии?"
        ),
        options=[
            "Онлайн",
            "Офлайн",
            "Не смогу присутствовать",
            "*Посмотреть ответы (для менторов)",
        ],
        is_anonymous=False,
        allows_multiple_answers=False,
    )


async def main() -> None:
    if not BOT_TOKEN:
        raise RuntimeError("Переменная BOT_TOKEN не установлена")

    bot = Bot(token=BOT_TOKEN)
    dispatcher = Dispatcher()

    dispatcher.include_router(router)

    await dispatcher.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())