def site_settings(request):
    """Контекстный процессор для передачи настроек сайта во все шаблоны"""
    return {
        'SITE_NAME': 'ВетДруг',
        'SITE_PHONE': '+7 (495) 123-45-67',
        'SITE_ADDRESS': 'г. Москва, ул. Зоологическая, д. 12',
        'SITE_EMAIL': 'info@vetdrug.ru',
        'SITE_HOURS': 'Ежедневно: 8:00 — 22:00',
    }