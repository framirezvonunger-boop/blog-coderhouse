
"""Vistas de la aplicación de publicaciones."""

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import PermissionDenied
from django.views.decorators.http import require_http_methods

from .models import Post
from .forms import PostForm, PerfilForm


def inicio(request):
    """Muestra las publicaciones en la página de inicio."""
    publicaciones = Post.objects.all()

    return render(
        request,
        "posts/inicio.html",
        {"publicaciones": publicaciones},
    )


def acerca_de_mi(request):
    """Muestra la información de la autora y del proyecto."""
    return render(request, "posts/acerca_de_mi.html")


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


@login_required
def editar(request, pk):
    """Permite al autor editar su publicación."""
    publicacion = get_object_or_404(Post, pk=pk)

    if publicacion.autor != request.user:
        raise PermissionDenied

    if request.method == "POST":
        formulario = PostForm(
            request.POST,
            request.FILES,
            instance=publicacion,
        )

        if formulario.is_valid():
            formulario.save()

            return redirect("detalle", pk=publicacion.pk)

    else:
        formulario = PostForm(instance=publicacion)

    return render(
        request,
        "posts/formulario.html",
        {
            "formulario": formulario,
            "publicacion": publicacion,
        },
    )


@login_required
@require_http_methods(["GET", "POST"])
def eliminar(request, pk):
    """Permite al autor eliminar su publicación."""
    publicacion = get_object_or_404(Post, pk=pk)

    if publicacion.autor != request.user:
        raise PermissionDenied

    if request.method == "POST":
        publicacion.delete()

        return redirect("inicio")

    return render(
        request,
        "posts/confirmar_eliminacion.html",
        {"publicacion": publicacion},
    )


@require_http_methods(["GET", "POST"])
def registrar(request):
    """Permite registrar nuevos usuarios en el blog."""
    if request.user.is_authenticated:
        return redirect("inicio")

    if request.method == "POST":
        formulario = UserCreationForm(request.POST)

        if formulario.is_valid():
            formulario.save()

            return redirect("login")

    else:
        formulario = UserCreationForm()

    return render(
        request,
        "registration/registro.html",
        {"formulario": formulario},
    )


@login_required
def perfil(request):
    """Muestra la información del usuario autenticado."""
    total_publicaciones = Post.objects.filter(
        autor=request.user
    ).count()

    return render(
        request,
        "registration/perfil.html",
        {
            "usuario": request.user,
            "total_publicaciones": total_publicaciones,
        },
    )


@login_required
@require_http_methods(["GET", "POST"])
def editar_perfil(request):
    """Permite al usuario editar su información personal."""
    if request.method == "POST":
        formulario = PerfilForm(
            request.POST,
            instance=request.user,
        )

        if formulario.is_valid():
            formulario.save()

            return redirect("perfil")

    else:
        formulario = PerfilForm(instance=request.user)

    return render(
        request,
        "registration/editar_perfil.html",
        {"formulario": formulario},
    )
