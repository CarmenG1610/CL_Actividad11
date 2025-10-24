from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin
from .models import EstudiantePublicador, EstudianteAutoriza, Publicacion, Usuario

# ==========================================================
# 📘 MODELOS DE LA REVISTA
# ==========================================================
admin.site.register(EstudiantePublicador)
admin.site.register(EstudianteAutoriza)
admin.site.register(Publicacion)
admin.site.register(Usuario)

# ==========================================================
# 👥 PERSONALIZACIÓN DEL ADMIN DE USUARIOS DEL SISTEMA
# ==========================================================

class CustomUserAdmin(UserAdmin):
    # ✅ Agregamos nueva columna para mostrar tipo de usuario
    list_display = ('username', 'email', 'first_name', 'last_name', 'tipo_usuario', 'is_staff')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    list_filter = ('is_staff', 'is_superuser', 'is_active')

    # 🔹 Función personalizada para mostrar el tipo de usuario
    def tipo_usuario(self, obj):
        if obj.is_superuser:
            return "Administrador"
        elif obj.is_staff:
            return "Staff"
        else:
            return "Usuario"
    tipo_usuario.short_description = "Tipo de usuario"  # Título de la columna

# 🔹 Reemplazamos el admin original de User por el personalizado
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)
