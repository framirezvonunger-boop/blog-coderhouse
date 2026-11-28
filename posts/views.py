"""Vistas de la aplicación de publicaciones."""

from django.shortcuts import render

from .models import Post


def inicio(request):
    """Muestra las publicaciones en la página de inicio."""
    publicaciones = Post.objects.all()

    return render(
        request,
        "posts/inicio.html",
        {"publicaciones": publicaciones},
    )