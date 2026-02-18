import asyncio
from app.health_check.servise.check import Check


async def check_services():
    """Запускает, бесконечный цикл для проверки ресурсов раз в 10 сек"""
    while True:

        await Check.check_all_resources_and_send_messages()
        await asyncio.sleep(10)