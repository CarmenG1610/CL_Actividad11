from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # ======================================================
    # 🌐 PÁGINAS PRINCIPALES
    # ======================================================
    path('home/', views.InicioView.as_view(), name='inicio'),
    path('contacto/', views.ContactoView.as_view(), name='contacto'),

    # ======================================================
    # 🎓 ESTUDIANTES
    # ======================================================
    path('estudiantes/', views.EstudiantesView.as_view(), name='estudiantes'),

    path('estudiantes_publicador/nuevo/', views.NuevoPublicadorView.as_view(), name='nuevo_publicador'),
    path('estudiantes_autoriza/nuevo/', views.NuevoAutorizaView.as_view(), name='nuevo_autoriza'),

    path('estudiantes_publicador/<int:pk>/', views.DetallePublicadorView.as_view(), name='detalle_publicador'),
    path('estudiantes_autoriza/<int:pk>/', views.DetalleAutorizaView.as_view(), name='detalle_autoriza'),

    path('estudiantes_publicador/<int:pk>/editar/', views.EditarPublicadorView.as_view(), name='editar_publicador'),
    path('estudiantes_autoriza/<int:pk>/editar/', views.EditarAutorizaView.as_view(), name='editar_autoriza'),

    # ======================================================
    # 📰 PUBLICACIONES Y COMENTARIOS
    # ======================================================
    path('publicaciones/', views.PublicacionesView.as_view(), name='publicaciones'),
    path('publicaciones/nuevo/', views.NuevaPublicacionView.as_view(), name='nueva_publicacion'),
    path('publicaciones/<int:pk>/', views.DetallePublicacionView.as_view(), name='detalle_publicacion'),
    path('publicaciones/<int:pk>/editar/', views.EditarPublicacionView.as_view(), name='editar_publicacion'),

    path('comentarios/nuevo/', views.NuevoComentarioView.as_view(), name='nuevo_comentario'),

    # ======================================================
    # 👥 USUARIOS PROPIOS DE LA APP
    # ======================================================
    path('usuarios/nuevo/', views.NuevoUsuarioView.as_view(), name='nuevo_usuario'),
    path('usuarios/', views.ListaUsuariosView.as_view(), name='lista_usuarios'),

    # ======================================================
    # 🔐 AUTENTICACIÓN (LOGIN / LOGOUT / REGISTRO)
    # ======================================================
    path('registrar/', views.RegistrarUsuarioView.as_view(), name='registrar_usuario'),

    # Página de inicio de sesión
    path('login/', auth_views.LoginView.as_view(
        template_name='revista_umg/login.html',
        redirect_authenticated_user=True  # Evita que los usuarios logueados vean el login
    ), name='login'),

    # Cierre de sesión con redirección al login
    path('logout/', auth_views.LogoutView.as_view(
        next_page='login'  # Redirige al login después de cerrar sesión
    ), name='logout'),
]
