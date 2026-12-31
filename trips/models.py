from django.conf import settings
from django.db import models

class Region(models.Model):
    name = models.CharField("Назва", max_length=80, unique=True)
    restricted = models.BooleanField("Безпекові обмеження", default=False)
    def __str__(self): return self.name

class Category(models.Model):
    name = models.CharField("Назва", max_length=60, unique=True)
    def __str__(self): return self.name

class Place(models.Model):
    name = models.CharField("Назва", max_length=120)
    region = models.ForeignKey(Region, on_delete=models.PROTECT)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    description = models.TextField("Опис", blank=True)
    lat = models.FloatField("Широта")
    lon = models.FloatField("Довгота")
    price = models.PositiveIntegerField("Вхід, грн", default=0)
    hours = models.FloatField("Тривалість візиту, год", default=2)
    rating = models.FloatField("Рейтинг (0–5)", default=4)
    def __str__(self): return self.name

class Trip(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=120)
    created = models.DateTimeField(auto_now_add=True)

class TripStop(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name="stops")
    place = models.ForeignKey(Place, on_delete=models.CASCADE)
    day = models.PositiveSmallIntegerField()
    order = models.PositiveSmallIntegerField()
    class Meta: ordering = ["day", "order"]
