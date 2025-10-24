from django.shortcuts import render, get_object_or_404
from django.urls import reverse_lazy
from django.contrib import messages
from django.views.generic import (
    TemplateView, ListView, CreateView, UpdateView, DetailView
)
from django.contrib.auth.models import User  # ✅ Para crear usuarios del sistema
from django.contrib.auth.forms import UserCreationForm  # ✅ Formulario nativo de registro
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator

from .models import (
    Publicacion, EstudianteAutoriza, EstudiantePublicador, Comentario, Usuario
)
from .forms import (
    EstudiantePublicadorForm, EstudianteAutorizaForm,
    PublicacionForm, ComentarioForm, UsuarioForm, RegistroUsuarioForm
)

# ==========================================================
# 🌐 PÁGINAS PRINCIPALES
# ==========================================================

@method_decorator(login_required, name='dispatch')
class InicioView(TemplateView):
    template_name = 'revista_umg/home.html'


class ContactoView(TemplateView):
    template_name = 'revista_umg/contacto.html'


# ==========================================================
# 🎓 ESTUDIANTES
# ==========================================================

@method_decorator(login_required, name='dispatch')
class EstudiantesView(TemplateView):
    template_name = 'revista_umg/estudiantes.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['estudiantes_autoriza'] = EstudianteAutoriza.objects.all()
        context['estudiantes_publicador'] = EstudiantePublicador.objects.all()
        return context


@method_decorator(login_required, name='dispatch')
class NuevoPublicadorView(CreateView):
    model = EstudiantePublicador
    form_class = EstudiantePublicadorForm
    template_name = 'revista_umg/nuevo_publicador.html'
    success_url = reverse_lazy('estudiantes')


@method_decorator(login_required, name='dispatch')
class NuevoAutorizaView(CreateView):
    model = EstudianteAutoriza
    form_class = EstudianteAutorizaForm
    template_name = 'revista_umg/nuevo_autoriza.html'
    success_url = reverse_lazy('estudiantes')


@method_decorator(login_required, name='dispatch')
class EditarPublicadorView(UpdateView):
    model = EstudiantePublicador
    form_class = EstudiantePublicadorForm
    template_name = 'revista_umg/nuevo_publicador.html'
    success_url = reverse_lazy('estudiantes')


@method_decorator(login_required, name='dispatch')
class EditarAutorizaView(UpdateView):
    model = EstudianteAutoriza
    form_class = EstudianteAutorizaForm
    template_name = 'revista_umg/nuevo_autoriza.html'
    success_url = reverse_lazy('estudiantes')


@method_decorator(login_required, name='dispatch')
class DetallePublicadorView(DetailView):
    model = EstudiantePublicador
    template_name = 'revista_umg/detalle_publicador.html'
    context_object_name = 'estudiante'


@method_decorator(login_required, name='dispatch')
class DetalleAutorizaView(DetailView):
    model = EstudianteAutoriza
    template_name = 'revista_umg/detalle_autoriza.html'
    context_object_name = 'estudiante'


# ==========================================================
# 📰 PUBLICACIONES Y COMENTARIOS
# ==========================================================

@method_decorator(login_required, name='dispatch')
class PublicacionesView(ListView):
    model = Publicacion
    template_name = 'revista_umg/lista_publicaciones.html'
    context_object_name = 'publicaciones'


@method_decorator(login_required, name='dispatch')
class NuevaPublicacionView(CreateView):
    model = Publicacion
    form_class = PublicacionForm
    template_name = 'revista_umg/nueva_publicacion.html'
    success_url = reverse_lazy('publicaciones')


@method_decorator(login_required, name='dispatch')
class EditarPublicacionView(UpdateView):
    model = Publicacion
    form_class = PublicacionForm
    template_name = 'revista_umg/nueva_publicacion.html'
    success_url = reverse_lazy('publicaciones')


@method_decorator(login_required, name='dispatch')
class DetallePublicacionView(DetailView):
    model = Publicacion
    template_name = 'revista_umg/detalle_publicacion.html'
    context_object_name = 'publicacion'


@method_decorator(login_required, name='dispatch')
class NuevoComentarioView(CreateView):
    model = Comentario
    form_class = ComentarioForm
    template_name = 'revista_umg/nuevo_comentario.html'
    success_url = reverse_lazy('publicaciones')


# ==========================================================
# 👥 USUARIOS (Actividad 9)
# ==========================================================

@method_decorator(login_required, name='dispatch')
class NuevoUsuarioView(CreateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = 'revista_umg/nuevo_usuario.html'
    success_url = reverse_lazy('inicio')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "Usuario guardado con éxito.")
        return response


@method_decorator(login_required, name='dispatch')
class ListaUsuariosView(ListView):
    model = Usuario
    template_name = 'revista_umg/lista_usuarios.html'
    context_object_name = 'usuarios'
    ordering = ['-fecha_registro']


# ==========================================================
# 🔐 REGISTRO DE USUARIOS DEL SISTEMA (Login / Admin)
# ==========================================================

class RegistrarUsuarioView(CreateView):
    form_class = RegistroUsuarioForm
    template_name = 'revista_umg/registrar_usuario.html'
    success_url = reverse_lazy('inicio')

    def form_valid(self, form):
        messages.success(self.request, "Usuario del sistema creado correctamente.")
        return super().form_valid(form)
