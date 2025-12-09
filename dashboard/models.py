from django.db import models
from django.utils import timezone

# Create your models here.

class Route(models.Model):
    name = models.CharField(max_length=200)
    start_point = models.CharField(max_length=200)
    end_point = models.CharField(max_length=200)
    distance = models.FloatField(null=True, blank=True)
    estimated_time = models.CharField(max_length=50, null=True, blank=True)
    is_favorite = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name}: {self.start_point} to {self.end_point}"

class Note(models.Model):
    route = models.ForeignKey('Route', on_delete=models.CASCADE, related_name='notes', null=True, blank=True)
    title = models.CharField(max_length=200)
    content = models.TextField()
    is_important = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class UserPreference(models.Model):
    theme = models.CharField(max_length=10, choices=[('light', 'Light'), ('dark', 'Dark')], default='light')
    preferred_transport = models.CharField(
        max_length=20,
        choices=[
            ('driving', 'Driving'),
            ('walking', 'Walking'),
            ('bicycling', 'Bicycling'),
            ('transit', 'Public Transport')
        ],
        default='driving'
    )
    
    def __str__(self):
        return f"Preferences (Theme: {self.theme}, Transport: {self.preferred_transport})"