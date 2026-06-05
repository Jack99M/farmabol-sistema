"""
Configuración de URLs para la aplicación de inventario.
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
]
