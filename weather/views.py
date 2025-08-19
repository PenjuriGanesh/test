from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect

from weather.forms import WeatherDataForm
from weather.models import WeatherData


def index(request):
    if request.method == 'POST':
        form = WeatherDataForm(request.POST)
        if form.is_valid():
            weather_data = form.save()
            return redirect('weather_detail', pk=weather_data.pk)
    else:
        form = WeatherDataForm()

    return render(request, 'index.html', {'form': form})


def success(request):
    return HttpResponse("Form submitted successfully!")


def weather_detail(request, pk):
    weather_data = get_object_or_404(WeatherData, pk=pk)
    return render(request, 'weather_detail.html', {'weather_data': weather_data})


def history(request):
    weather_data = WeatherData.objects.all()
    return render(request, 'history.html', {'weather_data': weather_data})


def delete_weather_data(request, pk):
    weather_data = get_object_or_404(WeatherData, pk=pk)
    weather_data.delete()
    return redirect('history')
