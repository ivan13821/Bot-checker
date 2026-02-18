import pytest
import tempfile
import os
from unittest.mock import patch
from config.config import Config


class TestConfig:
    """Тесты для класса Config"""

    @pytest.fixture
    def create_temp_config(self):
        """Создание временного конфигурационного файла"""
        config_content = """
        [postgresql]
        postgresql_host=localhost
        postgresql_port=5432
        postgresql_user=tester
        postgresql_database=test_db
        postgresql_password=12345
        
        [click_house]
        clickhouse_host=localhost
        clickhouse_port=8123
        clickhouse_database=test_db
        clickhouse_user=tester
        clickhouse_password=12345
        
        [telegram]
        token=1111111111:XXXXXXXXXXXXXXXXXXXXX_eai2qiumA1iyA
        """

        # Создаем временный файл
        with tempfile.NamedTemporaryFile(mode='w', suffix='.ini', delete=False) as f:
            f.write(config_content)
            f.flush()
            temp_file = f.name

        yield temp_file

        # Удаляем временный файл после теста
        os.unlink(temp_file)



    @pytest.fixture
    def patch_config_filename(self, create_temp_config):
        """Патчим имя файла конфигурации"""
        with patch('config.config.filename', create_temp_config):
            yield


    def test_port(self, patch_config_filename):
        """Тест успешного получения порта"""
        token = Config.get_tg_api_token()

        assert token == "1111111111:XXXXXXXXXXXXXXXXXXXXX_eai2qiumA1iyA"



    def test_clickhouse(self, patch_config_filename):
        """Тест получения конфигов ClickHouse"""

        configs = Config.click_house()

        assert configs["clickhouse_host"] == "localhost"
        assert isinstance(configs["clickhouse_port"], int)
        assert configs["clickhouse_port"] == 8123
        assert configs["clickhouse_user"] == "tester"
        assert configs["clickhouse_database"] == "test_db"
        assert configs["clickhouse_password"] == "12345"
