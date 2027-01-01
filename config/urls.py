from django.contrib import admin
from django.urls import path, include
from trips import views
urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("django.contrib.auth.urls")),
    path("register/", views.register, name="register"),
    path("", views.places, name="places"),
    path("plan/", views.plan, name="plan"),
    path("trips/", views.saved, name="saved"),
    path("trips/<int:pk>/", views.report, name="report"),
    path("trips/<int:pk>/delete/", views.delete_trip, name="delete_trip"),
    path("places/<int:pk>/", views.place_detail, name="place"),
]
