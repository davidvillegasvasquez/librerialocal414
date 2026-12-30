from django.shortcuts import render
#Vistas para operaciones crud en usuarios desde el navegador (conexión con estado):
from django.contrib.auth.decorators import user_passes_test, permission_required, login_required
from django.contrib.auth.models import Group
from .forms import CustomUserCreationForm, CustomUserChangeForm
from django.contrib.auth import get_user_model
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from django.views import generic
from django.urls import reverse_lazy
from rest_framework_simplejwt.views import TokenObtainPairView
from .serializadores import TenantTokenObtainPairSerializer

class TenantTokenObtainPairView(TokenObtainPairView):
    serializer_class = TenantTokenObtainPairSerializer

# Función para verificar si el usuario es superior (ej. is_staff o miembro de un grupo)
def es_usuario_superior(usuario):
    return usuario.is_authenticated and usuario.is_staff

#Para las vistas basada en funciones, no se puede usar @method_decorator, sino decoradores normales. El orden importa, primero login_required, los otros dos, indiferente: 
@login_required
@never_cache
@user_passes_test(es_usuario_superior)
def crear_usuario_inferior(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            # Guardamos el usuario pero pausamos la escritura en BD con commit=False
            nuevo_usuario = form.save(commit=False)
            
            # Aquí asignas el rango o permisos específicos
            # Ejemplo: asignar un rol específico (requiere que tengas el modelo Group)
            grupo_inferior = Group.objects.get(name='miembros de la libreria')
            #Asigna el usuario creador
            nuevo_usuario.creador = request.user
            nuevo_usuario.save()
          
            nuevo_usuario.groups.add(grupo_inferior)
            
            # Alternativa: simplemente hacerlo 'is_staff = False' explícitamente
            #nuevo_usuario.is_staff = False 
            #nuevo_usuario.save()
            return HttpResponseRedirect(reverse('vistaHome')) # Redirige a donde desees
    else:
        form = CustomUserCreationForm()
        
    return render(request, 'crear_usuario.html', {'form': form})

#Lista de usuarios de un grupo específico
@method_decorator(login_required, name='dispatch')
@method_decorator(never_cache, name='dispatch')
class UsuariosPorGrupoListView(generic.ListView):
    model = get_user_model()
    template_name = 'usuarios_biblioteca.html'
    context_object_name = 'usuarios'

    def get_queryset(self):
        # Obtenemos el nombre del grupo desde la URL o usamos el valor por defecto
        self.grupo_nombre = self.kwargs.get('grupo_nombre', 'miembros de la libreria')
        
        try:
            # Intentamos buscar el grupo
            grupo = Group.objects.get(name=self.grupo_nombre)
            self.grupo_existe = True
            return grupo.user_set.all()
        except Group.DoesNotExist:
            # Si no existe, marcamos la bandera en False y devolvemos un queryset vacío
            self.grupo_existe = False
            return self.model.objects.none()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['grupo'] = self.grupo_nombre
        context['grupo_existe'] = self.grupo_existe
        return context

#Formulario de actualización de usuario
@method_decorator(login_required, name='dispatch')
@method_decorator(never_cache, name='dispatch')
class UsuarioUpdateView(generic.UpdateView):
    model = get_user_model()
    form_class = CustomUserChangeForm
    template_name = 'usuario_update_form.html'
    # Redirige a la misma lista de usuarios una vez guardado con éxito
    success_url = reverse_lazy('vistaHome') 

@method_decorator(login_required, name='dispatch')
@method_decorator(never_cache, name='dispatch')
class UsuarioDeleteView(generic.DeleteView):
    model = get_user_model()
    template_name = 'confirmarBorrarUsuario.html' # Plantilla de confirmación
    success_url = reverse_lazy('vistaHome')
