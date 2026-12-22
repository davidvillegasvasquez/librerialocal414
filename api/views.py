from django.shortcuts import render

# Create your views here.

#Vistas de django rest framework a base de serializadores:

from django.contrib.auth.models import Group #, User
from rest_framework import permissions, viewsets
from .serializadores import *
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework import status
from django.db import transaction
from rest_framework_simplejwt.views import TokenObtainPairView

class TenantTokenObtainPairView(TokenObtainPairView):
    serializer_class = TenantTokenObtainPairSerializer

class Libros(generics.ListCreateAPIView):
    """
    Vista de endpoint de tipo generics.ListCreateAPIView, serializada con serializers.HyperlinkedModelSerializer, para listar todos los libros (list) usando el método http get, o crear(create) uno nuevo con el método http post.
    """
    #Permisos necesario para usar con la autenticación con simplejwt:
    permission_classes = [IsAuthenticated] #[AllowAny]

    queryset = Libro.objects.all()
    serializer_class = SerializadorLibro
    
class LibroDetalle(generics.RetrieveUpdateDestroyAPIView):
    """
    Vista de endpoint de tipo generics.RetrieveUpdateDestroyAPIView, serializada con serializers.HyperlinkedModelSerializer, para recuperar un libro(retrieve), actualizarlo(update), o eliminarlo(destroy).
    """
    permission_classes = [IsAuthenticated] #[AllowAny]

    queryset = Libro.objects.all()
    serializer_class = SerializadorLibro

class Autores(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated] #[AllowAny]

    queryset = Autor.objects.all()
    serializer_class = SerializadorAutor

class AutorDetalle(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated] #[AllowAny]

    queryset = Autor.objects.all()
    serializer_class = SerializadorAutor

class Generos(generics.ListAPIView):
    permission_classes = [IsAuthenticated] #[AllowAny]

    queryset = Genero.objects.all()
    serializer_class = SerializadorGenero

class GeneroDetalle(generics.RetrieveAPIView):
    permission_classes = [IsAuthenticated] #[AllowAny]

    queryset = Genero.objects.all()
    serializer_class = SerializadorGenero

class Lenguajes(generics.ListAPIView):
    permission_classes = [IsAuthenticated] #[AllowAny]

    queryset = Lenguaje.objects.all()
    serializer_class = SerializadorLenguaje

class LenguajeDetalle(generics.RetrieveAPIView):
    permission_classes = [IsAuthenticated] #[AllowAny]

    queryset = Lenguaje.objects.all()
    serializer_class = SerializadorLenguaje

#Hacemos un pundo de entrada para nuestra api drf:
from rest_framework.decorators import api_view
from rest_framework.reverse import reverse

@api_view(["GET", "POST", "PATCH", "DELETE"])
def api_root(request, format=None):
    return Response(
        {
            "autores": reverse("autor-list", request=request, format=format),
            "libros": reverse("libro-list", request=request, format=format),
            "generos": reverse("genero-list", request=request, format=format),
            "lenguajes": reverse("lenguaje-list", request=request, format=format),
        }
    )