from django.urls import path, include
from rest_framework_simplejwt.views import TokenRefreshView
from usuarios.views import TenantTokenObtainPairView
from . import views
from rest_framework.urlpatterns import format_suffix_patterns

urlpatterns = [
    path('token/', TenantTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    #path('apiauth/auth/', include('dj_rest_auth.urls')),
    #path('apiauth/auth/registration/', include('dj_rest_auth.registration.urls')),
    path("", views.api_root),
    path('autores/', views.Autores.as_view(), name="autor-list"),
    path("autores/<int:pk>/", views.AutorDetalle.as_view(), name="autor-detail"),
    path('libros/', views.Libros.as_view(), name="libro-list"),
    path('libros/<int:pk>/', views.LibroDetalle.as_view(), name="libro-detail"), 
    path('generos/', views.Generos.as_view(), name="genero-list"),
    path('generos/<int:pk>/', views.GeneroDetalle.as_view(), name="genero-detail"),
    path('lenguajes/', views.Lenguajes.as_view(), name="lenguaje-list"),
    path('lenguajes/<int:pk>/', views.LenguajeDetalle.as_view(), name="lenguaje-detail"),
]

urlpatterns = format_suffix_patterns(urlpatterns)
