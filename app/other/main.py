from aiogram.fsm.state import StatesGroup, State
from aiogram import F, Router, Bot, types
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext


router = Router()



@router.message(Command("start"))
async def start(message: types.Message, state: FSMContext):
    """ Приветствие """

    chat_id = message.chat.id
    chat_title = message.chat.title

    print(f"✅ Получено сообщение из группы: {chat_title}")
    print(f"📌 ID группы: {chat_id}")
    print(f"📌 Тип чата: {message.chat.type}")

    return await message.answer("Привет, я бот для отслеживания падения систем!")
