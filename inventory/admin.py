"""
Configuración del panel de administración para la aplicación de inventario.
"""
from django.contrib import admin
from .models import Producto, Venta, DetalleVenta

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    """
    Administración de productos con filtros y búsqueda.
    """
    list_display = ('codigo', 'nombre', 'precio', 'stock', 'laboratorio')
    search_fields = ('codigo', 'nombre', 'laboratorio')
    list_filter = ('laboratorio',)

class DetalleVentaInline(admin.TabularInline):
    """
    Interfaz inline para gestionar detalles de venta dentro de la venta.
    """
    model = DetalleVenta
    extra = 1

@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    """
    Administración de ventas con visualización de detalles asociados.
    """
    list_display = ('id', 'fecha', 'total')
    inlines = [DetalleVentaInline]
