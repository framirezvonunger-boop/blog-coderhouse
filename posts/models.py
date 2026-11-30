
"""Modelos de datos de la aplicación de publicaciones."""

from django.db import models
from django.conf import settings


class Post(models.Model):
    """Representa una publicación del blog."""

    titulo = models.CharField(max_length=200)
    subtitulo = models.CharField(max_length=250)
    contenido = models.TextField()

    imagen = models.ImageField(
        upload_to="posts/",
        null=True,
        blank=True
    )

    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        """Configuración del modelo Post."""

        ordering = ["-fecha_creacion"]

    def __str__(self):
        """Devuelve el título de la publicación."""
        return str(self.titulo)
