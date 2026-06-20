from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart
from storage import add_subscriber

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    """Обработчик команды /start"""
    user_id = message.from_user.id
    add_subscriber(user_id)
    
    await message.answer(
        "Привет! Я начал мониторинг новых объявлений. 🚗\n"
        "Как только появится что-то новое, я сразу пришлю уведомление!"
    )