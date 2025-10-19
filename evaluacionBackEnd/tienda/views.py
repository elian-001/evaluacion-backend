from django.shortcuts import render
from .models import Producto

def inicio(request):
    context = {}
    productos = Producto.objects.all()
    context['productos'] = productos
    return render(request, 'inicio.html', context)

def detalle_producto(request, id):
    context = {}
    producto = Producto.objects.get(id=id)
    context['producto'] = producto
    return render(request, 'detalle.html', context)

def productos_categoria(request, categoria):
    context = {}
    productos = Producto.objects.filter(categoria__iexact=categoria)
    context['productos'] = productos
    context['categoria'] = categoria
    return render(request, 'categoria.html', context)

