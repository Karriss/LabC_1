# Импортируем модуль для работы с операционной системой
import os
# Импортируем Path для работы с путями файловой системы
from pathlib import Path

# Импортируем Env для работы с переменными окружения
from environs import Env

# Создаем экземпляр Env для чтения переменных окружения
env = Env()
# Читаем переменные из файла .env (если есть)
env.read_env()

# ---------------------------------------------------------LOAD ENVIRONMENT VAR
# Безопасность: секретный ключ для Django (шифрование сессий, паролей и т.д.)
SECRET_KEY = env.str(
    "SECRET_KEY",
    default="django-insecure-pp6rfj83429fhjndu89v2702fhkuj902d2@65!+=$satw167",  # Ключ по умолчанию только для разработки
)
# Выбор базы данных: PostgreSQL или SQLite
USE_POSTGRESQL = env.bool("USE_POSTGRESQL", default=False)
# Режим отладки: True для разработки, False для продакшена
DEBUG = env.bool("DEBUG", default=True)
# Список разрешенных хостов (доменов) для безопасности
ALLOWED_HOSTS = env.list(
    "ALLOWED_HOSTS",
    default=[
        "localhost",
        "127.0.0.1",
        "[::1]",  # IPv6 localhost
        "testserver"  # Для тестирования
    ],
)

# Настройки базы данных PostgreSQL
DB_NAME = env.str("DB_NAME", default="DB_NAME")  # Имя базы данных
DB_USER = env.str("POSTGRES_USER", default="username")  # Пользователь БД
DB_PASSWORD = env.str("POSTGRES_PASSWORD", default="smart-password123")  # Пароль
DB_HOST = env.str("DB_HOST", default="db")  # Хост БД (обычно контейнер Docker)
DB_PORT = env.int("DB_PORT", default=5432)  # Порт PostgreSQL

# Настройки CORS (Cross-Origin Resource Sharing) для доступа с других доменов
CSRF_TRUSTED_ORIGINS = ['https://crm-ambassadors.hopto.org']  # Доверенные источники для CSRF
CORS_ALLOW_ALL_ORIGINS = True  # Разрешить все источники (только для разработки!)
CORS_ALLOW_CREDENTIALS = True  # Разрешить отправку кук и авторизационных данных

# Локализация
LANGUAGE_CODE = env.str("LANGUAGE_CODE", default="ru-RU")  # Язык интерфейса
TIME_ZONE = env.str("TIME_ZONE", default="Europe/Moscow")  # Часовой пояс
# -----------------------------------------------------------------------------

# Базовая директория проекта (корневая папка)
BASE_DIR = Path(__file__).resolve().parent.parent

# Списки приложений Django
DJANGO_APPS = [
    "django.contrib.admin",  # Админ-панель
    "django.contrib.auth",  # Система аутентификации
    "django.contrib.contenttypes",  # Система типов контента
    "django.contrib.sessions",  # Система сессий
    "django.contrib.messages",  # Система сообщений
    "django.contrib.staticfiles",  # Работа со статическими файлами
]

# Сторонние приложения (установленные через pip)
THIRD_PARTY_APPS = [
    "rest_framework",  # Django REST Framework для API
    "rest_framework.authtoken",  # Токен-аутентификация для API
    "djoser",  # Библиотека для аутентификации (регистрация, вход и т.д.)
    "django_filters",  # Фильтрация для DRF
    "drf_spectacular",  # Генерация документации OpenAPI/Swagger
    "corsheaders",  # Обработка CORS заголовков
    "notifications",  # Система уведомлений
]

# Локальные приложения проекта
LOCAL_APPS = [
    "api.v1.apps.ApiConfig",  # API версии 1
    "ambassadors.apps.AmbassadorsConfig",  # Приложение амбассадоров
    "core.apps.CoreConfig",  # Базовое приложение (общие функции)
    "users.apps.UsersConfig",  # Приложение пользователей
    "merch.apps.MerchConfig",  # Приложение мерча (брендированной продукции)
    "content.apps.ContentConfig",  # Приложение контента (публикации, контент-план)
]

# Объединяем все приложения
INSTALLED_APPS = DJANGO_APPS + THIRD_PARTY_APPS + LOCAL_APPS

# Промежуточное ПО (middleware) - обработчики запросов/ответов
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",  # Безопасность
    "django.contrib.sessions.middleware.SessionMiddleware",  # Сессии
    "corsheaders.middleware.CorsMiddleware",  # CORS заголовки (должен быть как можно выше)
    "django.middleware.common.CommonMiddleware",  # Общая обработка запросов
    "django.middleware.csrf.CsrfViewMiddleware",  # Защита от CSRF атак
    "django.contrib.auth.middleware.AuthenticationMiddleware",  # Аутентификация
    "django.contrib.messages.middleware.MessageMiddleware",  # Сообщения
    "django.middleware.clickjacking.XFrameOptionsMiddleware",  # Защита от clickjacking
]

# Корневая конфигурация URL
ROOT_URLCONF = "config.urls"

# Настройки шаблонов
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",  # Движок шаблонов Django
        "DIRS": [],  # Дополнительные директории с шаблонами
        "APP_DIRS": True,  # Искать шаблоны в папках templates приложений
        "OPTIONS": {
            "context_processors": [  # Процессоры контекста (добавляют переменные в шаблоны)
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# WSGI приложение для развертывания
WSGI_APPLICATION = "config.wsgi.application"

# Настройки базы данных
if USE_POSTGRESQL:
    # Конфигурация для PostgreSQL (продакшен)
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",  # Драйвер PostgreSQL
            "NAME": DB_NAME,
            "USER": DB_USER,
            "PASSWORD": DB_PASSWORD,
            "HOST": DB_HOST,
            "PORT": DB_PORT,
        }
    }
else:
    # Конфигурация для SQLite (разработка)
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",  # Файл базы данных в корне проекта
        }
    }

# Валидаторы паролей (проверка сложности паролей)
AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",  # Проверка схожести с данными пользователя
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",  # Минимальная длина
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",  # Запрет распространенных паролей
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",  # Запрет чисто числовых паролей
    },
]

# Включение интернационализации (i18n)
USE_I18N = True

# Использование часовых поясов
USE_TZ = True

# Настройки статических файлов (CSS, JS, изображения)
STATIC_URL = '/static/'  # URL-префикс для статических файлов
STATIC_ROOT = BASE_DIR / 'collected_static'  # Директория для сбора статики (collectstatic)

# Автоматическое поле для первичных ключей
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Настройки медиа-файлов (загружаемые пользователями)
MEDIA_URL = "/media/"  # URL-префикс для медиа-файлов
MEDIA_ROOT = os.path.join(BASE_DIR, "media")  # Директория для хранения медиа-файлов

# Кастомная модель пользователя
AUTH_USER_MODEL = "users.ExtendedUser"

# -----------------------------------------------------------------DRF SETTINGS
# Настройки Django REST Framework
REST_FRAMEWORK = {
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticated",  # По умолчанию требуется аутентификация
    ],
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",  # Пагинация
    "PAGE_SIZE": 8,  # Количество элементов на странице
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.TokenAuthentication",  # Аутентификация по токену
    ],
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",  # Генерация схемы OpenAPI
}

# В режиме отладки добавляем дополнительные методы аутентификации
if DEBUG:
    REST_FRAMEWORK["DEFAULT_AUTHENTICATION_CLASSES"] = [
        "rest_framework.authentication.TokenAuthentication",
        "rest_framework.authentication.BasicAuthentication",  # Базовая аутентификация
        "rest_framework.authentication.SessionAuthentication",  # Аутентификация через сессии
    ]

# --------------------------------------------------------------DJOSER SETTINGS
# Настройки Djoser (аутентификация и управление пользователями)
DJOSER = {
    "SERIALIZERS": {
        "current_user": "api.v1.serializers.users_serializer.CustomUserSerializer",  # Кастомный сериализатор пользователя
    },
    "LOGIN_FIELD": "email",  # Использовать email вместо username для входа
}

# ---------------------------------------------------------SPECTACULAR_SETTINGS
# Настройки drf-spectacular для генерации документации API
SPECTACULAR_SETTINGS = {
    "TITLE": "CRM API",  # Заголовок документации
    "DESCRIPTION": (
        'API-Документация для SPA "CRM Амбассадоры".<br>'
        'Хакатон "CRM Амбассадоры" Яндекс-Практикум 2024г. Команда № 1.'
    ),  # Описание API
    "VERSION": "0.1.0",  # Версия API
    "SCHEMA_PATH_PREFIX": "/api/v1/",  # Префикс для всех эндпоинтов API
    "SERVE_INCLUDE_SCHEMA": False,  # Не включать сырую схему в ответ
}

# --------------------------------------------------------------------CONSTANTS
# Константы проекта для ограничения длины полей в моделях
NAME_LENGTH = 250  # Максимальная длина для имен и названий
STATUS_LENGTH = 50  # Максимальная длина для статусов