# Импортируем модуль для работы с операционной системой
# Нужен для работы с переменными окружения
import os

# Импортируем функцию для создания ASGI-приложения Django
# ASGI (Asynchronous Server Gateway Interface) - асинхронный стандарт для Python веб-приложений
from django.core.asgi import get_asgi_application

# Устанавливаем переменную окружения, указывающую на файл настроек Django
# Это необходимо для того, чтобы Django знал, какие настройки использовать
# 'config.settings' - путь к модулю настроек вашего проекта
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

# Создаем ASGI-приложение, которое будет обслуживать ваш Django-проект
# Это основная точка входа для ASGI-серверов (Daphne, Uvicorn, Hypercorn и др.)
# Серверы будут использовать этот объект 'application' для обработки запросов
application = get_asgi_application()