"""Vistas de la aplicación de publicaciones."""

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from .models import Post
from .forms import PostForm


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


@login_required
def crear(request):
    """Permite crear una nueva publicación."""
    if request.method == "POST":
        formulario = PostForm(request.POST, request.FILES)

        if formulario.is_valid():
            publicacion = formulario.save(commit=False)
            publicacion.autor = request.user
            publicacion.save()

            return redirect("detalle", pk=publicacion.pk)

    else:
        formulario = PostForm()

    return render(
        request,
        "posts/formulario.html",
        {"formulario": formulario},
    )