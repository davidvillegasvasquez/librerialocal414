from django.urls import path, re_path
from . import views
from django.contrib import admin #Aunque no se vé el uso del admin aquí, si no lo importo se presenta la excepción "LookupError: No installed app with label 'admin'".


urlpatterns = [
    path('usuarios/crear-usuario/', views.crear_usuario_inferior, name='crear_usuario'),
    path('usuarios/<str:miembros_de_la_libreria>/', views.UsuariosPorGrupoListView.as_view(), name='lista_usuarios_grupo'),
    # Ruta para actualizar y borrar un usuario específico usando su primary key (pk)
    path('usuarios/<int:pk>/editar/', views.UsuarioUpdateView.as_view(), name='editar_usuario'),
    path('usuarios/<int:pk>/eliminar/', views.UsuarioDeleteView.as_view(), name='eliminar_usuario'),
]