import json
from datetime import datetime, timedelta
from pathlib import Path
import requests

from app.health_check.send_message import SendMessage


class Check:
    """Класс для проверки сервисов и БД"""

    time_last_parse = None
    json_file_path = Path.joinpath(Path(__file__).parent.parent.parent.parent, "services.json")
    data = {}
    ping = {}


    @staticmethod
    async def check_all_resources_and_send_messages():
        """Проверяет все ресурсы, живы ли они"""
        types = {
            "service": Check._check_service
        }

        data = Check._get_data()


        for key, value in data.items():
            if not types["service"](value):

                if key not in Check.ping.keys():

                    Check.ping[key] = datetime.now()
                    await SendMessage.send_message(key)


                elif datetime.now() - Check.ping[key] > timedelta(minutes=30):
                    print(datetime.now() - Check.ping[key])
                    Check.ping[key] = datetime.now()
                    await SendMessage.send_message(key)




    @staticmethod
    def check_all_resources():
        """Проверяет все ресурсы по запросу"""

        answer = []
        types = {
            "service": Check._check_service
        }

        data = Check._get_data()

        for key, value in data.items():

            if not types["service"](value):
                answer.append(f"🚨 Сервис {key} недоступен\n")

            else:
                answer.append(f"✨ Сервис {key} - успешное подключение\n")

        return '\n'.join(answer)




    @staticmethod
    def _get_data() -> dict:
        """Парсит json, из файла. Парсит каждые 5 минут"""

        if Check.time_last_parse is not None and datetime.now() - Check.time_last_parse < timedelta(minutes=5):
            return Check.data

        with open(Check.json_file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
            Check.data = data
            return data




    @staticmethod
    def _check_service(service_info: dict) -> bool:
        """Проверяет доступен ли наш сервис"""

        return str(requests.get(service_info["url"]).json()) == str(service_info["answer"])