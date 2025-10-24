from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import (
    EstudiantePublicador,
    EstudianteAutoriza,
    Publicacion,
    Comentario,
    Usuario,
)

# ==========================================================
# 🎓 FORMULARIOS DE ESTUDIANTES
# ==========================================================

class EstudiantePublicadorForm(forms.ModelForm):
    class Meta:
        model = EstudiantePublicador
        fields = ['nombre', 'apellido', 'correo', 'telefono', 'puesto']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellido'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Correo electrónico'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Teléfono'}),
            'puesto': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Puesto'}),
        }


class EstudianteAutorizaForm(forms.ModelForm):
    class Meta:
        model = EstudianteAutoriza
        fields = ['nombre', 'apellido', 'correo', 'telefono', 'puesto']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellido'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Correo electrónico'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Teléfono'}),
            'puesto': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Puesto'}),
        }


# ==========================================================
# 📰 FORMULARIOS DE PUBLICACIONES Y COMENTARIOS
# ==========================================================

class PublicacionForm(forms.ModelForm):
    class Meta:
        model = Publicacion
        fields = ['titulo', 'contenido', 'estudiante_publicador', 'estudiante_autoriza']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Título'}),
            'contenido': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Contenido'}),
            'estudiante_publicador': forms.Select(attrs={'class': 'form-control'}),
            'estudiante_autoriza': forms.Select(attrs={'class': 'form-control'}),
        }


class ComentarioForm(forms.ModelForm):
    class Meta:
        model = Comentario
        fields = ['publicacion', 'estudiante', 'contenido']
        widgets = {
            'publicacion': forms.Select(attrs={'class': 'form-control'}),
            'estudiante': forms.Select(attrs={'class': 'form-control'}),
            'contenido': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Escribe tu comentario'}),
        }


# ==========================================================
# 👥 FORMULARIO PARA USUARIOS DE LA APP (Actividad 9)
# ==========================================================

class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['nombre', 'apellido', 'correo', 'telefono', 'tipo_usuario']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellido'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Correo electrónico'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Teléfono'}),
            'tipo_usuario': forms.Select(attrs={'class': 'form-control'}),
        }


# ==========================================================
# 🔐 FORMULARIO DE REGISTRO DE USUARIOS DEL SISTEMA (LOGIN / ADMIN)
# ==========================================================

class RegistroUsuarioForm(UserCreationForm):
    email = forms.EmailField(required=True, label="Correo electrónico")
    first_name = forms.CharField(max_length=100, label="Nombre")
    last_name = forms.CharField(max_length=100, label="Apellidos")

    class Meta:
        model = User
        fields = ["username", "email", "first_name", "last_name", "password1", "password2"]
        labels = {
            "username": "Nombre de usuario",
            "password1": "Contraseña",
            "password2": "Confirmar contraseña",
        }
        widgets = {
            "username": forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre de usuario'}),
            "email": forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Correo electrónico'}),
            "first_name": forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre'}),
            "last_name": forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellidos'}),
        }

    def save(self, commit=True):
        """Guarda el usuario y los datos adicionales."""
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        if commit:
            user.save()
        return user
