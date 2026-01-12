import logging
from logging.handlers import RotatingFileHandler

# Создаем логгер
logger = logging.getLogger()
logger.setLevel(logging.INFO)


# Форматтер с единой структурой
formatter = logging.Formatter(
    '%(asctime)s - %(levelname)s - %(name)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# # Основной обработчик для всех логов
# all_logs_handler = RotatingFileHandler(
#     'logs/all_logs.log',
#     maxBytes=5*1024*1024,  # 5 MB
#     backupCount=3,
#     encoding='utf-8'
# )
# all_logs_handler.setFormatter(formatter)

# Обработчик только для ошибок
error_handler = RotatingFileHandler(
    'logs/errors.log',
    maxBytes=5*1024*1024,
    backupCount=3,
    encoding='utf-8'
)
error_handler.setLevel(logging.ERROR)
error_handler.setFormatter(formatter)

# Консольный обработчик (опционально)
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)

# Добавляем все обработчики
# logger.addHandler(all_logs_handler)
logger.addHandler(error_handler)
logger.addHandler(console_handler)


KEY_ENCRYPTION = "bLRw5rCr3E5CETUU"
db_config = {"host": "**",
             "user": "**",
             "password": "***",
             "database": "**"}

bot_token = "***"
bot_id = None

HEADERS = {
    "Authorization": "657a99df3f951dea1ba03c5f7627f9f3",
    "Content-Type": "application/json; charset=utf-8"
}
