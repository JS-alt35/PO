from django.db import models

class Pelicula(models.Model):
    titulo = models.CharField(max_length=100)
    descripcion = models.TextField()
    duracion = models.IntegerField(help_text="Duración en minutos")
    imagen = models.ImageField(upload_to='peliculas/', null=True, blank=True)

    def __str__(self):
        return self.titulo

class Funcion(models.Model):
    pelicula = models.ForeignKey(Pelicula, on_delete=models.CASCADE)
    sala = models.CharField(max_length=20)
    fecha_hora = models.DateTimeField()

    def __str__(self):
        return f"{self.pelicula.titulo} - {self.fecha_hora}"

class Asiento(models.Model):
    funcion = models.ForeignKey(Funcion, on_delete=models.CASCADE)
    fila = models.CharField(max_length=1)
    numero = models.IntegerField()
    reservado = models.BooleanField(default=False)

    def __str__(self):
        return f"Asiento {self.fila}{self.numero} - {self.funcion}"

class Comentario(models.Model):
    nombre = models.CharField(max_length=50)
    texto = models.TextField()
    creado = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comentario de {self.nombre}"

class Reserva(models.Model):
    funcion = models.ForeignKey(Funcion, on_delete=models.CASCADE)
    asiento = models.ForeignKey(Asiento, on_delete=models.CASCADE)
    nombre_usuario = models.CharField(max_length=100)
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Reserva de {self.nombre_usuario} - {self.asiento}"
