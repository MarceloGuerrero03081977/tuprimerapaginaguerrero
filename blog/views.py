from django.shortcuts import render
from blog.models import Autor, Articulo, Seccion
from blog.forms import AutorForm, ArticuloForm, SeccionForm

def inicio(request):
    return render(request, "blog/inicio.html")

def formularios(request):
    if request.method == "POST":
        if "btnAutor" in request.POST:
            form = AutorForm(request.POST)
            if form.is_valid():
                info = form.cleaned_data
                Autor(nombre=info['nombre'], apellido=info['apellido'], email=info['email']).save()
        elif "btnArticulo" in request.POST:
            form = ArticuloForm(request.POST)
            if form.is_valid():
                info = form.cleaned_data
                Articulo(titulo=info['titulo'], contenido=info['contenido'], fecha=info['fecha']).save()
        elif "btnSeccion" in request.POST:
            form = SeccionForm(request.POST)
            if form.is_valid():
                info = form.cleaned_data
                Seccion(nombre=info['nombre']).save()

    return render(request, "blog/formularios.html", {
        "f_autor": AutorForm(), "f_articulo": ArticuloForm(), "f_seccion": SeccionForm()
    })

def buscar_articulo(request):
    articulos = []
    busqueda = request.GET.get('titulo')
    if busqueda:
        articulos = Articulo.objects.filter(titulo__icontains=busqueda)
    return render(request, "blog/busqueda.html", {"articulos": articulos})

# Create your views here.
