import logging
import logging.config
import sys
from pathlib import Path



PROJECT_ROOT = Path(__file__).parent.parent
LOG_DIR = PROJECT_ROOT / "logs"

logging.getLogger('aiogram').setLevel(logging.WARNING)


LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'standard': {
            'format': '[%(asctime)s] %(levelname)s - %(name)s: %(message)s'
        },
        'detailed': {
            'format': '%(asctime)s [%(levelname)s] %(name)s:%(funcName)s:%(lineno)d - %(message)s',
            'datefmt': '%Y-%m-%d %H:%M:%S'
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'level': 'INFO',
            'formatter': 'standard',
            'stream': sys.stdout,
        },
        'security': {
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': Path.joinpath(LOG_DIR, "security.log"),
            'level': 'DEBUG',
            'formatter': 'standard',
            'maxBytes': 10*1024*1024,
            'encoding': 'utf8',
        },
        'app': {
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': Path.joinpath(LOG_DIR, "app.log"),
            'level': 'INFO',
            'formatter': 'standard',
            'maxBytes': 10*1024*1024,
            'encoding': 'utf8',
        },
        'error_file': {
            'class': 'logging.FileHandler',
            'level': 'DEBUG',
            'formatter': 'standard',
            'filename': Path.joinpath(LOG_DIR, "error.log"),
            'encoding': 'utf8',
        },
    },
    'loggers': {
        '': {
            'handlers': ['console', 'error_file'],
            'level': 'DEBUG',
            'propagate': True
        },
        'app': {
            'handlers': ['app', 'error_file'],
            'level': 'INFO',
            'propagate': False
        },
        'security': {
            'handlers': ['security', 'error_file'],
            'level': 'DEBUG',
            'propagate': False
        }
    }
}


def setup_logging():
    """Инициализация системы логирования"""

    # Создаем папку для логов
    LOG_DIR.mkdir(exist_ok=True)

    # Применяем конфигурацию
    logging.config.dictConfig(LOGGING_CONFIG)

    # Получаем корневой логгер для логирования инициализации
    logger = logging.getLogger(__name__)
    logger.info("Логирование инициализировано")

    return logger