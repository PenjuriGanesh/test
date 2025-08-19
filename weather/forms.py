from weather.models import WeatherData
from django import forms


class WeatherDataForm(forms.ModelForm):
    class Meta:
        model = WeatherData
        fields = ['city', 'gender', 'forecast_type']
        