import asyncio
from aiogram import Bot, Dispatcher
import logging
from config.logger import setup_logging


setup_logging()
logger = logging.getLogger(__name__)

from security.middleware import StopSpamMiddleware
from app import health_check_router, check_services, other_router
from config import Config



async def start():

    bot = Bot(token=Config.get_tg_api_token())

    dp = Dispatcher()

    #Важна последовательность вызовов
    dp.include_routers(health_check_router, other_router)

    dp.callback_query.outer_middleware(StopSpamMiddleware())
    dp.message.outer_middleware(StopSpamMiddleware())

    logger.info("Приложение запущено!")

    await dp.start_polling(bot)





async def main():
    await asyncio.gather(
        check_services(),
        start()
    )

if __name__ == "__main__":
    logger.info("Запуск отслеживания сервисов и приложения...")
    asyncio.run(main())
