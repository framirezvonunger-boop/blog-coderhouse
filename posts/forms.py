"""Formularios de la aplicación de publicaciones."""

from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    """Formulario para crear y editar publicaciones."""

    class Meta:
        """Configuración del formulario."""

        model = Post

        fields = [
            "titulo",
            "subtitulo",
            "contenido",
            "imagen",
        ]