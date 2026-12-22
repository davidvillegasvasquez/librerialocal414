from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import TenantTokenObtainPairView
from . import views

urlpatterns = [
    path('token/', TenantTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path("apirest", views.api_root),
    path('apirest/autores/', views.Autores.as_view(), name="autor-list"),
    path("apirest/autores/<int:pk>/", views.AutorDetalle.as_view(), name="autor-detail"),
    path('apirest/libros/', views.Libros.as_view(), name="libro-list"),
    path('apirest/libros/<int:pk>/', views.LibroDetalle.as_view(), name="libro-detail"), 
    path('apirest/generos/', views.Generos.as_view(), name="genero-list"),
    path('apirest/generos/<int:pk>/', views.GeneroDetalle.as_view(), name="genero-detail"),
    path('apirest/lenguajes/', views.Lenguajes.as_view(), name="lenguaje-list"),
    path('apirest/lenguajes/<int:pk>/', views.LenguajeDetalle.as_view(), name="lenguaje-detail"),
]
