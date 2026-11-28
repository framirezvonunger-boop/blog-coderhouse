"""Configuración del panel de administración de publicaciones."""

from django.contrib import admin
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """Administra las publicaciones del blog."""

    list_display = (
        "titulo",
        "autor",
        "fecha_creacion",
        "fecha_actualizacion",
    )
    search_fields = ("titulo", "subtitulo", "contenido")
    list_filter = ("fecha_creacion", "autor")
    ordering = ("-fecha_creacion",)