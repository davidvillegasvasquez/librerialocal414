from django import forms
from django.forms import ModelForm
from .models import LibroInstancia, Autor, Libro

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
import datetime #for checking renewal date range.

class ModeloFormRenovDeLibros(ModelForm):
    """
    
    """
    def clean_debidoderegresar(self):
        fecha = self.cleaned_data['debidoderegresar']
        #Nota para el enfoque ModelForm (el que estamos usando): la propiedad método debe llamarse como nombre reservado django, clean_nombredelcampoenelmodelo,
#en este caso, clean_debidoderegresar, y el self.cleaned_data['nombredelcampoenelmodelo'], es decir, self.cleaned_data['debidoderegresar'] tanto aquí como en su vista respectiva, renovacionLibroPorLibrero.

        if fecha < datetime.date.today():
            raise ValidationError(_('Fecha inválida - renovación al pasado!!!'))

        #Check date is in range librarian allowed to change (+4 weeks).
        if fecha > datetime.date.today() + datetime.timedelta(weeks=4):
            raise ValidationError(_('Fecha inválida - renovación más allá de las 4 semanas'))

        # Remember to always return the cleaned fecha.
        return fecha

    class Meta:
        model = LibroInstancia
        #Configuramos los campos del modelo que vamos a utilizar:
        fields = ['debidoderegresar',]
        labels = { 'debidoderegresar': _('Fecha de renovación'), }
        help_texts = { 'debidoderegresar': _('Introduzca una fecha entre ahora y 4 semanas arriba (lo normal son 3).'), }
        #Para hacer un widget de introducción de fecha tipo calendario sólo de selección, usamos forms.DateInput con los atributos type en date y onkeydown en return false:
        widgets = {'debidoderegresar': forms.DateInput(attrs={'type': 'date', 'onkeydown': 'return false', 'placeholder': 'YYYY-MM-DD'}),}


class FormAutorYsusLibros(forms.Form):
    """
Campo para la selección de la categoría (relacionada con Categoria). Note que no hay que inicializar el campo de selección de autores a nivel de html en la plantilla, sinó que se hace desde aquí desde un principio queryset=Autor.objects.all()
   """ 
    autores = forms.ModelChoiceField(queryset=Autor.objects.all(), widget=forms.Select(attrs={'class': 'form-control', 'id': 'id_autor'}), label="Autor", required=False)

    # Definición e inicialización a none para el lado muchos o foreignkey:
    librosDelAutor = forms.ModelChoiceField(queryset=Libro.objects.none(), widget=forms.Select(attrs={'class': 'form-control', 'id': 'id_librosDelAutor'}), label="Sus libros",required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Almacena el queryset del campo muchos (foreignkey), en este caso, libros del autor:
        self.fields['librosDelAutor'].queryset = Libro.objects.none()
        if 'autores' in self.data:
            try:
                autorSeleccionadoEnModelChoiceField = self.data.get('autores')
                
                self.fields['librosDelAutor'].queryset = Libro.objects.all().filter(autor=autorSeleccionadoEnModelChoiceField) # Usa el nombre de tu campo de relación
               
            except (ValueError, TypeError):
                pass # No se hace nada si no hay objeto_principal o no es válido

#----------------------------------------------------------------------------

#Formularios para construir el formulario dinámico por pasos django-formtools:

class FormularioAutor(forms.ModelForm): 
 
    #CHOICES = [(choice.pk, f'{choice.nombre}, {choice.apellido}') for choice in Autor.objects.all()]
    autor = forms.ModelChoiceField(
        queryset=Autor.objects.all(),
        label="Autor",
        empty_label="Seleccione un autor" 
    )

    identif_autor = forms.ModelChoiceField(queryset=Autor.objects.all(), label='Autor') 
    
    class Meta: 
        model = Autor 
        fields = '__all__' 
      
class FormularioLibros(forms.ModelForm): 
  
    def __init__(self, *args, **kwargs):   
        choice = kwargs.pop('choice', None)   
        super(FormularioLibros, self).__init__(*args, **kwargs) 

        if choice is not None: 
            self.fields['sus_libros'] = forms.ModelChoiceField(queryset=Libro.objects.all()) 
    
    class Meta: 
        model = Libro 
        fields = [] 

#-----------------------------------------------------
#Formulario inlineformset_factory: se hace aquí a pesar de lo corto para llevar una coherencia en el proyecto

from django.forms import inlineformset_factory

# Crea un FormSet para los libros de un autor
inlineFormsetParaAutorYsusLibros = inlineformset_factory(Autor, Libro, fields=('titulo', 'isbn', 'genero'), extra=0, can_delete=False) #can_delete=False hace que no aparezca un checkbox de eliminar en cada subformulario.

"""
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
#Recuerde que ya no importamos from django.contrib.auth.models import User, puesto que implementamos un usuario personalizado:
from django.contrib.auth import get_user_model
#MiUsuario = get_user_model() # Obtiene tu usuario personalizado correctamente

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
"""
