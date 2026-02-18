from configparser import ConfigParser
import os

filename = 'config/config.ini'
parser = ConfigParser()


class Config:
    """ Класс для получения конфигурационных данных """

    @staticmethod
    def __parse_env(configs: list[str]) -> dict:
        """Функция для парсинга данных из env"""

        result = {}

        for i in configs:

            result[i] = os.getenv(i.upper(), "")
            if result[i] == "":
                raise f"Error virtual environment has not {i.upper()}"

        return result



    @staticmethod
    def __parse_ini(section: str, options: list) -> dict:
        """Функция для парсинга данных из ini"""

        parser.read(filename, "utf-8")

        answer = {}

        if parser.has_section(section):
            for i in options:
                answer[i] = parser.get(section, i)
        else:
            raise Exception(f'Ошибка получения данных. Секция {section} не найдена в файле {filename}')

        return answer


    @staticmethod
    def __parse(section: str, options: list) -> dict:
        """Вызывает нужную функцию в зависимости от того, какое окружение: тестовое или прод"""

        if os.getenv("ENVIRONMENT", "") == "":
            return Config.__parse_ini(section=section, options=options)
        else:
            return Config.__parse_env(configs=options)




    @staticmethod
    def get_tg_api_token():

        return Config.__parse("telegram", ['token'])["token"]





    @staticmethod
    def get_tg_group_id():

        return Config.__parse("telegram", ['group_id'])["group_id"]

