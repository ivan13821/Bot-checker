from aiogram import Bot
from config import Config
import logging

logger = logging.getLogger(__name__)


class SendMessage:
    """Отправляет сообщения разрабочикам"""

    @staticmethod
    async def send_message(system: str):
        try:
            bot = Bot(Config.get_tg_api_token())
            await bot.send_message(
                chat_id=Config.get_tg_group_id(),
                text=f"🚨 *ВНИМАНИЕ!*\n\n Не могу достучаться до системы *{system}*, вероятно она упала. Проверь, пожалуйста это",
                parse_mode="Markdown"
            )
        except Exception as e:
            logger.warning(f"Ошибка отправки: {e}")
