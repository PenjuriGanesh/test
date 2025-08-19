from django.urls import path

from weather.views import index, success, weather_detail, history, delete_weather_data

urlpatterns = [
    path("", index, name="index"),
    path("success/", success, name="success"),
    path('weather/<int:pk>/', weather_detail, name='weather_detail'),
    path('weather_delete/<int:pk>/', delete_weather_data, name='delete_weather_data'),
    path('history/', history, name='history'),

]