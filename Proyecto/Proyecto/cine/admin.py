from django.contrib import admin
from .models import Pelicula, Funcion, Asiento, Comentario, Reserva

admin.site.register(Pelicula)
admin.site.register(Funcion)
admin.site.register(Asiento)
admin.site.register(Comentario)
admin.site.register(Reserva)
