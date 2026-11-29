
"""Formularios de la aplicación de publicaciones."""

from django import forms
from django.contrib.auth.models import User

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


class PerfilForm(forms.ModelForm):
    """Formulario para editar los datos personales del usuario."""

    class Meta:
        """Configuración del formulario de perfil."""

        model = User

        fields = [
            "first_name",
            "last_name",
            "email",
        ]

        labels = {
            "first_name": "Nombre",
            "last_name": "Apellido",
            "email": "Correo electrónico",
        }

