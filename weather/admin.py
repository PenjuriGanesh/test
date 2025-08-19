from django.contrib import admin

from weather.models import WeatherData


@admin.register(WeatherData)
class WeatherDataAdmin(admin.ModelAdmin):
    list_display = ('city', 'gender', 'forecast_type', 'created_at', 'updated_at')
    list_filter = ('city', 'gender', 'forecast_type')
    search_fields = ('city', 'gender', 'forecast_type')
    ordering = ['-created_at']
    date_hierarchy = 'created_at'
