from typing import Any, Callable, Dict, Awaitable
from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, Message, CallbackQuery, InlineQuery
import time
import logging


# Словарь со временем отправки последнего сообщения
timer = {}

logger = logging.getLogger(__name__)


class StopSpamMiddleware(BaseMiddleware):
    """Защита приложения действует до app"""

    def flud(self, event) -> bool:
        """Функция для отслеживания спама"""
        try:
            time_last_send = timer[event.from_user.id]
        except KeyError:
            timer[event.from_user.id] = time.time()
            return False

        if time.time() - time_last_send > 1:
            timer[event.from_user.id] = time.time()
            return False
        else:
            return True

    async def __call__(
            self,
            handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
            event: TelegramObject,
            data: Dict[str, Any]
    ) -> Any:



        username = None
        if isinstance(event, (Message, CallbackQuery, InlineQuery)):
            username = event.from_user.username


        # Проверка флуда (антиспам)
        if self.flud(event):
            logger.info(f"Пользователь {username} спамит бота")

            return await self.__send_message(event,
                                      "⚠️ Вы отправляете слишком много запросов.\nПожалуйста, подождите немного."
                                      )



        return await handler(event, data)





    async def __send_message(self, event: TelegramObject, text: str):
        """Универсальный метод отправки сообщения"""
        if isinstance(event, Message):
            await event.answer(text)
        elif isinstance(event, CallbackQuery):
            await event.message.answer(text)