from django.conf import settings
from django.db import models

class Region(models.Model):
    name = models.CharField("Назва", max_length=80, unique=True)
    restricted = models.BooleanField("Безпекові обмеження", default=False)
    class Meta:
        verbose_name, verbose_name_plural = "Область", "Області"
    def __str__(self): return self.name

class Category(models.Model):
    name = models.CharField("Назва", max_length=60, unique=True)
    class Meta:
        verbose_name, verbose_name_plural = "Категорія", "Категорії"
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
    photo = models.URLField("Посилання на фото", max_length=500, blank=True)
    photo_author = models.CharField("Автор і ліцензія фото", max_length=200, blank=True)
    class Meta:
        verbose_name, verbose_name_plural = "Місце", "Місця"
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
