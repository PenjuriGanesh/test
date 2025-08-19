from django.db import models


class WeatherData(models.Model):
    city = models.CharField(max_length=100)
    gender = models.CharField(max_length=25, choices=[('Male', 'Male'), ('Female', 'Female')], default='Male')
    forecast_type = models.CharField(max_length=30, choices=[('Current', 'Current'), ('Future', 'Future')],
                                     default='Current')
    forecast_response = models.JSONField(null=True, blank=True, default=dict)
    ai_suggestion = models.JSONField(null=True, blank=True, default=dict)
    product_suggestion = models.JSONField(null=True, blank=True, default=list)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.city

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Weather Data'
        verbose_name_plural = 'Weather Data'
