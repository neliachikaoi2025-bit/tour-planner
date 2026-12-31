from django.contrib import admin
from .models import Region, Category, Place
admin.site.register([Region, Category, Place])
