from django.apps import AppConfig


class BookingConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'booking'

    def ready(self):
        # import signals if any
        try:
            import booking.signals  # noqa
        except Exception:
            pass
