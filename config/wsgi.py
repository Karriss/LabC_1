# Импортируем модуль для работы с операционной системой
# Нужен для работы с переменными окружения
import os

# Импортируем функцию для создания WSGI-приложения Django
# WSGI (Web Server Gateway Interface) - стандартный интерфейс для Python веб-приложений
from django.core.wsgi import get_wsgi_application

# Устанавливаем переменную окружения, указывающую на файл настроек Django
# Это необходимо для того, чтобы Django знал, какие настройки использовать
# 'config.settings' - путь к модулю настроек вашего проекта
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

# Создаем WSGI-приложение, которое будет обслуживать ваш Django-проект
# Это основная точка входа для WSGI-серверов (Gunicorn, uWSGI, Waitress и др.)
# Веб-серверы будут использовать этот объект 'application' для обработки запросов
application = get_wsgi_application()