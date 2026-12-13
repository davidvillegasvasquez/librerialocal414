# urls_public.py
from django.contrib import admin
from django.urls import path
#from django.views.generic import TemplateView
from . import views

# Esto afecta ÚNICAMENTE al botón "Cerrar sesión" del panel de administración
admin.site.logout_url = '/admin/login/'

urlpatterns = [
    path('admin/', admin.site.urls),
    # Una landing page pública o redirección limpia para la raíz
    path("", views.landing_page, name="landing"),
]
