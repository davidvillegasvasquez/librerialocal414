from django.contrib.auth.forms import UserCreationForm, UserChangeForm
#Recuerde que ya no importamos from django.contrib.auth.models import User, puesto que implementamos un usuario personalizado:
from django.contrib.auth import get_user_model

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = get_user_model()
        fields = ("email", "first_name", "last_name")

class CustomUserChangeForm(UserChangeForm):
    class Meta(UserChangeForm.Meta):
        model = get_user_model()
        fields = ("email", "first_name", "last_name")
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # OPCIONAL: Eliminar el texto de ayuda o cambiar widgets
        if 'password' in self.fields:
            self.fields.pop('password') # Quita el campo de clave si no lo quieres
