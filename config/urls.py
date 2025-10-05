# Импортируем настройки проекта Django
from django.conf import settings
# Импортируем функцию для обслуживания медиа-файлов во время разработки
from django.conf.urls.static import static
# Импортируем административную панель Django
from django.contrib import admin
# Импортируем функции для работы с URL-маршрутами
from django.urls import include, path

# Основной список URL-маршрутов проекта
urlpatterns = [
    # Административная панель Django - доступна по адресу /admin/
    path("admin/", admin.site.urls),
    
    # Подключаем URL-маршруты API версии 1 - все API endpoints будут доступны по /api/v1/
    path("api/v1/", include("api.v1.urls")),
]

# Предпросмотр картинок при разработке.
# Этот блок работает ТОЛЬКО когда DEBUG = True (режим разработки)
if settings.DEBUG:
    # Добавляем маршрут для обслуживания медиа-файлов (загруженных пользователями)
    # Это позволяет просматривать загруженные изображения, файлы и т.д. через браузер
    urlpatterns += static(
        settings.MEDIA_URL,  # URL-префикс для медиа-файлов (например: /media/)
        document_root=settings.MEDIA_ROOT  # Физическая директория с медиа-файлами
    )
    
# ВАЖНО: В продакшене (DEBUG = False) медиа-файлы должны обслуживаться веб-сервером 
# (nginx, Apache), а не Django, для лучшей производительности и безопасности.