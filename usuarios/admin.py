from django.contrib import admin
#Para colocar una columna que muestre el grupo a que pertenece el usuario. Recuerde que un usuario puede pertenecer a varios grupos.
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from .models import CustomUser

# Register your models here.

admin.site.register(CustomUser)

"""
@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    # Agrega tu método personalizado a list_display
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'mostrar_grupos')

    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        # CAMBIA 'user__groups' POR 'groups' AQUÍ:
        return queryset.prefetch_related('groups')

    @admin.display(description='Grupos')
    def mostrar_grupos(self, obj):
        # Une los nombres de los grupos separados por coma
        return ", ".join([group.name for group in obj.groups.all()])
"""
