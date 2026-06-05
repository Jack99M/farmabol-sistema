"""
Módulo de modelos para la gestión de inventario y ventas de FARMABOL.
Contiene la lógica de negocio para productos, ventas y descuento de stock.
"""
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver

class Producto(models.Model):
    """
    Representa un producto farmacéutico en el inventario.
    """
    codigo = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=200)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    laboratorio = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.nombre} ({self.codigo})"

class Venta(models.Model):
    """
    Representa una transacción de venta realizada en la farmacia.
    """
    fecha = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"Venta #{self.id} - {self.fecha}"

class DetalleVenta(models.Model):
    """
    Detalle individual de un producto dentro de una venta.
    """
    venta = models.ForeignKey(Venta, related_name='detalles', on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.IntegerField()
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)

    def save(self, *args, **kwargs):
        """
        Calcula el subtotal y descuenta el stock del producto al guardar.
        """
        self.subtotal = self.precio_unitario * self.cantidad
        if not self.pk: # Solo si es un registro nuevo
            self.producto.stock -= self.cantidad
            self.producto.save()
        super().save(*args, **kwargs)

@receiver(post_save, sender=DetalleVenta)
def actualizar_total_venta(instance, **kwargs):
    """
    Actualiza el total de la venta sumando todos sus detalles asociados.
    """
    _ = kwargs # Evitar advertencia de argumento no usado
    venta = instance.venta
    total = sum(detalle.subtotal for detalle in venta.detalles.all())
    Venta.objects.filter(id=venta.id).update(total=total)
