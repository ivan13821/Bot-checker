<div align="center">
  
  # Bot-checker

  ![Python](https://img.shields.io/badge/python-3.9+-blue.svg?style=for-the-badge&logo=python&logoColor=white)
  ![Telegram](https://img.shields.io/badge/telegram-bot-2CA5E0.svg?style=for-the-badge&logo=telegram&logoColor=white)
  ![Aiogram](https://img.shields.io/badge/aiogram-3.x-red.svg?style=for-the-badge)
  ![License](https://img.shields.io/badge/license-MIT-green.svg?style=for-the-badge)
  
  **Сервис мониторинга, который всегда на страже ваших ресурсов!** 🛡️

  [🚀 Функционал](#-функционал) •
  [🤖 Команды](#-команды-бота) •
  [⚙️ Запуск](#-запуск) •
  [📦 Шаблон JSON](#-шаблон-json) •
  [🛠 Стек](#-стек-технологий)

</div>

---

## 📖 Описание 

> Бот создан, чтобы отслеживать доступность ресурсов и своевременно уведомлять разработчиков о проблемах.  
> **Это нужно, чтобы быстро реагировать на инциденты!** ⚡


---

## 🚀 Функционал

| Статус | Возможность | Описание                                             |
|:------:|-------------|------------------------------------------------------|
| ✅ | **Периодическая проверка** | Каждые 10 секунд мониторит доступность сервисов      |
| ✅ | **HTTP-endpoint'ы** | Проверка любых HTTP ресурсов                         |
| ✅ | **Telegram уведомления** | Мгновенное оповещение при падении сервиса            |
| ✅ | **Повторные оповещения** | Напоминание каждые 30 минут, если проблема не решена |
| ✅ | **Ручная проверка** | Команда `/check` для быстрой диагностики             |
| ✅ | **Антиспам** | Защита от частых запросов (Middleware)               |

---

## 🤖 Команды бота

<div align="center">

| Команда  | Описание | Пример ответа |
|:--------:|----------|---------------|
| `/start` | 🎬 Запуск бота и приветствие | *"Добро пожаловать! Я бот-мониторинг..."* |
| `/check` | 🏥 Проверка статуса всех сервисов | *"✅ Сервис Auth - успешное подключение"* |

</div>

---

## ⚙️ Запуск

### Предварительные требования

- Установленный Python 3.9 или выше
- Telegram бот (получить у [@BotFather](https://t.me/BotFather))
- ID группы для уведомлений

### Пошаговая инструкция

```bash
# 1. Клонируем репозиторий
git clone https://github.com/ivan13821/bot-checker.git
cd bot-checker

# 2. Создаем и активируем виртуальное окружение
python -m venv venv

# Для Windows:
venv\Scripts\activate
# Для Linux/Mac:
source venv/bin/activate

# 3. Устанавливаем зависимости
pip install -r requirements.txt

# 4. Настраиваем конфигурацию
# Создайте файл config/config.ini по шаблону config/config.ini.default
# Заполните services.json согласно шаблону ниже

# 5. Запускаем бота
python main.py
```

## Шаблон JSON

```json
{
  "имя сервиса": {
    "type": "тип сервиса: service или database",
    "url": "URL для проверки",
    "answer": "Ответ, который должен дать endpoint"
  }
}
```

## 🛠 Стек технологий

- Python 3.9+
- Aiogram 3.x
- aiohttp / requests
- asyncio

## Авторы

- [ivashka138](https://github.com/ivan13821)