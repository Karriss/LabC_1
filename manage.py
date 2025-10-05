#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    # Устанавливаем переменную окружения с настройками Django
    # Указывает Django, какой файл настроек использовать для проекта
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    
    try:
        # Пытаемся импортировать execute_from_command_line из Django
        # Эта функция обрабатывает все команды manage.py (runserver, migrate и т.д.)
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        # Если Django не установлен или недоступен в PYTHONPATH
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    
    # Выполняем команду, переданную через командную строку
    # sys.argv содержит список аргументов командной строки
    # Например: ['manage.py', 'runserver', '8000']
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    # Точка входа при запуске скрипта напрямую
    # Вызывается когда выполняем: python manage.py [command]
    main()