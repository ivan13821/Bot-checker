from aiogram.fsm.state import StatesGroup, State
from aiogram import F, Router, Bot, types
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext

from app.health_check.servise.check import Check

router = Router()



@router.message(Command("check"))
async def start(message: types.Message, state: FSMContext):
    """ Проверяет все ресурсы """

    answer = Check.check_all_resources()

    return await message.answer(answer)
