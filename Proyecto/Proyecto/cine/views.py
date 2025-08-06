from django.shortcuts import render, get_object_or_404, redirect
from .models import Pelicula, Funcion, Asiento, Comentario, Reserva
from django.utils import timezone

def inicio(request):
    return render(request, 'cine/inicio.html')

def funciones(request):
    funciones = Funcion.objects.select_related('pelicula').order_by('fecha_hora')
    return render(request, 'cine/funciones.html', {'funciones': funciones})

def asientos(request, funcion_id):
    funcion = get_object_or_404(Funcion, id=funcion_id)
    asientos = Asiento.objects.filter(funcion=funcion).order_by('fila', 'numero')
    return render(request, 'cine/asientos.html', {'funcion': funcion, 'asientos': asientos})

def comentarios(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        texto = request.POST.get('comentario')
        if nombre and texto:
            Comentario.objects.create(nombre=nombre, texto=texto)
            return redirect('comentarios')
    comentarios = Comentario.objects.order_by('-creado')
    return render(request, 'cine/comentarios.html', {'comentarios': comentarios})

def confirmacion(request):
    return render(request, 'cine/confirmacion.html')

def login_view(request):
    return render(request, 'cine/login.html')

def registro_view(request):
    return render(request, 'cine/registro.html')

def admin_panel(request):
    funciones = Funcion.objects.all()
    comentarios = Comentario.objects.all()
    return render(request, 'cine/admin.html', {'funciones': funciones, 'comentarios': comentarios})
