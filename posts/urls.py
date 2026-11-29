
"""Rutas de la aplicación de publicaciones."""

from django.urls import path
from . import views


urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("about/", views.acerca_de_mi, name="acerca_de_mi"),
    path("posts/crear/", views.crear, name="crear"),
    path("posts/<int:pk>/", views.detalle, name="detalle"),
    path("posts/<int:pk>/editar/", views.editar, name="editar"),
    path("posts/<int:pk>/eliminar/", views.eliminar, name="eliminar"),
    path("accounts/registro/", views.registrar, name="registrar"),
    path("accounts/perfil/", views.perfil, name="perfil"),
    path("accounts/perfil/editar/", views.editar_perfil, name="editar_perfil"),
]
