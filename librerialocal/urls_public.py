# urls_public.py
from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView

# Esto afecta ÚNICAMENTE al botón "Cerrar sesión" del panel de administración
admin.site.logout_url = '/admin/login/'

urlpatterns = [
    path('admin/', admin.site.urls),
    # Una landing page pública o redirección limpia para la raíz
    path('', TemplateView.as_view(template_name='public_home.html'), name='public_home'),
]
