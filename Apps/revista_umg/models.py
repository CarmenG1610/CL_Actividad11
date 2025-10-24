from django.db import models
from django.contrib.auth.models import User

# ==========================================================
# 🎓 ESTUDIANTES (Publicadores / Autorizadores)
# ==========================================================

class EstudiantePublicador(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo = models.EmailField(max_length=150, unique=True, null=True, blank=True)
    telefono = models.CharField(max_length=15, null=True, blank=True)
    puesto = models.CharField(max_length=100, null=True, blank=True)
    fecha_creacion = models.DateField(auto_now_add=True)

    class Meta:
        verbose_name = "Estudiante Publicador"
        verbose_name_plural = "Estudiantes Publicadores"

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class EstudianteAutoriza(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo = models.EmailField(max_length=150, unique=True, null=True, blank=True)
    telefono = models.CharField(max_length=15, null=True, blank=True)
    puesto = models.CharField(max_length=100, null=True, blank=True)
    fecha_creacion = models.DateField(auto_now_add=True)

    class Meta:
        verbose_name = "Estudiante Autorizador"
        verbose_name_plural = "Estudiantes Autorizadores"

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


# ==========================================================
# 📰 PUBLICACIONES Y COMENTARIOS
# ==========================================================

class Publicacion(models.Model):
    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    estudiante_publicador = models.ForeignKey(
        EstudiantePublicador,
        on_delete=models.CASCADE,
        related_name="publicaciones"
    )
    estudiante_autoriza = models.ForeignKey(
        EstudianteAutoriza,
        on_delete=models.CASCADE,
        related_name="autorizaciones"
    )
    fecha_creacion = models.DateField(auto_now_add=True)

    class Meta:
        verbose_name = "Publicación"
        verbose_name_plural = "Publicaciones"

    def __str__(self):
        return f"{self.titulo} ({self.fecha_creacion})"


class Comentario(models.Model):
    publicacion = models.ForeignKey(
        Publicacion,
        on_delete=models.CASCADE,
        related_name='comentarios'
    )
    estudiante = models.ForeignKey(
        EstudiantePublicador,  # solo publicadores pueden comentar
        on_delete=models.CASCADE
    )
    contenido = models.TextField()
    fecha_creacion = models.DateField(auto_now_add=True)

    class Meta:
        verbose_name = "Comentario"
        verbose_name_plural = "Comentarios"

    def __str__(self):
        return f"Comentario de {self.estudiante} en {self.publicacion}"


# ==========================================================
# 👥 USUARIOS PERSONALIZADOS DE LA APP (Actividad 9)
# ==========================================================

class Usuario(models.Model):
    TIPOS_USUARIO = [
        ('publicador', 'Publicador'),
        ('autorizador', 'Autorizador'),
    ]

    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=15, null=True, blank=True)
    tipo_usuario = models.CharField(max_length=20, choices=TIPOS_USUARIO)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"

    def __str__(self):
        return f"{self.nombre} {self.apellido} ({self.get_tipo_usuario_display()})"


# ==========================================================
# 🔐 PERFIL DE USUARIO (EXTENSIÓN DEL USUARIO DJANGO)
# ==========================================================

class PerfilUsuario(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    correo = models.EmailField(max_length=150, null=True, blank=True)
    telefono = models.CharField(max_length=15, null=True, blank=True)
    tipo_usuario = models.CharField(
        max_length=20,
        choices=[
            ('administrador', 'Administrador'),
            ('publicador', 'Publicador'),
            ('autorizador', 'Autorizador'),
        ],
        default='publicador'
    )

    class Meta:
        verbose_name = "Perfil de Usuario"
        verbose_name_plural = "Perfiles de Usuario"

    def __str__(self):
        return f"{self.user.username} - {self.tipo_usuario}"
