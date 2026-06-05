"""
Definición de vistas para el sistema de inventario y dashboard de FARMABOL.
"""
from django.shortcuts import render
from django.utils import timezone
from django.db.models import Sum
from .models import Producto, Venta

def dashboard(request):
    """
    Vista del dashboard que muestra alertas de stock y ventas del día.
    """
    # Productos con stock bajo (< 5 unidades)
    stock_bajo = Producto.objects.filter(stock__lt=5)
    
    # Total de ventas del día actual
    hoy = timezone.now().date()
    ventas_hoy = Venta.objects.filter(fecha__date=hoy)
    total_ventas_hoy = ventas_hoy.aggregate(total_dia=Sum('total'))['total_dia'] or 0
    
    context = {
        'stock_bajo': stock_bajo,
        'ventas_hoy': ventas_hoy,
        'total_ventas_hoy': total_ventas_hoy,
        'fecha': hoy
    }
    
    return render(request, 'inventory/dashboard.html', context)
