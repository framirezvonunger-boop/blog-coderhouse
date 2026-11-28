"""Vistas de la aplicación de publicaciones."""

from django.shortcuts import render, get_object_or_404

from .models import Post


def inicio(request):
    """Muestra las publicaciones en la página de inicio."""
    publicaciones = Post.objects.all()

    return render(
        request,
        "posts/inicio.html",
        {"publicaciones": publicaciones},
    )


def detalle(request, pk):
    """Muestra el detalle de una publicación."""
    publicacion = get_object_or_404(Post, pk=pk)

    return render(
        request,
        "posts/detalle.html",
        {"publicacion": publicacion},
    )