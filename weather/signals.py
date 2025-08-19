from django.db.models.signals import post_save
from django.dispatch import receiver

from weather.background_tasks import run_in_thread, fetch_weather_data
from weather.models import WeatherData


@receiver(post_save, sender=WeatherData)
def weather_data_saved(sender, instance, created, **kwargs):
    if created:
        print(f"WeatherData instance created: {instance}")
        run_in_thread(fetch_weather_data, instance)

