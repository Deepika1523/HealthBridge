from django.urls import path, include
from appointment import admin
from .import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("appointment/", include("appointment.urls")),
]