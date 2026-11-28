"""Rutas de la aplicación de publicaciones."""

from django.urls import path

from . import views


urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("posts/crear/", views.crear, name="crear"),
    path("posts/<int:pk>/", views.detalle, name="detalle"),
]