from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpRequest, Http404
from .models import Produto, Categoria


def index(request:HttpRequest):
    produtos = Produto.objects.all()

    context = {
        "produtos": produtos
    }

    return render(request, "catalogo/index.html", context)

# Create your views here.
