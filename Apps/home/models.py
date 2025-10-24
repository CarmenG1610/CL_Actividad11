from django.db import models

class Estudiante(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    creacion = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class Curso(models.Model):
    nombre = models.CharField(max_length=100)
    creacion = models.DateField(auto_now_add=True)
    estudiantes = models.ManyToManyField(Estudiante)

    def __str__(self):
        return self.nombre
#Tarea
class EstudianteAutor(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    creacion = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class EstudianteAutorizador(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    creacion = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Publicacion(models.Model):
    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    fecha = models.DateField(auto_now_add=True)
    autor = models.ForeignKey(EstudianteAutor, on_delete=models.CASCADE)
    autorizado_por = models.ForeignKey(EstudianteAutorizador, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.titulo} - {self.fecha}"