import os
import django
import random
from datetime import timedelta
from django.utils import timezone

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.contrib.auth.models import Group, Permission, User
from django.contrib.contenttypes.models import ContentType
from django.apps import apps
from inventory.models import Producto, Venta, DetalleVenta

def setup_roles():
    # Crear Grupos
    admin_group, _ = Group.objects.get_or_create(name='ADMIN')
    vendedor_group, _ = Group.objects.get_or_create(name='VENDEDOR')

    # Obtener permisos
    producto_ct = ContentType.objects.get_for_model(apps.get_model('inventory', 'Producto'))
    venta_ct = ContentType.objects.get_for_model(apps.get_model('inventory', 'Venta'))

    admin_permissions = Permission.objects.filter(content_type__in=[producto_ct, venta_ct])
    admin_group.permissions.set(admin_permissions)

    vendedor_permissions = Permission.objects.filter(
        content_type__in=[producto_ct, venta_ct],
        codename__in=['view_producto', 'add_venta', 'view_venta', 'add_detalleventa', 'view_detalleventa']
    )
    vendedor_group.permissions.set(vendedor_permissions)

    # Usuarios
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@farmabol.com', 'admin123')
        print("Superusuario 'admin' creado")

    if not User.objects.filter(username='vendedor').exists():
        vendedor = User.objects.create_user('vendedor', 'vendedor@farmabol.com', 'vendedor123')
        vendedor.groups.add(vendedor_group)
        print("Usuario 'vendedor' creado")

def populate_data():
    print("Poblando datos de prueba...")
    
    # Productos de ejemplo
    productos_data = [
        {'codigo': 'PAR-001', 'nombre': 'Paracetamol 500mg', 'precio': 1.50, 'stock': 50, 'lab': 'Bagó'},
        {'codigo': 'IBU-002', 'nombre': 'Ibuprofeno 400mg', 'precio': 2.00, 'stock': 3, 'lab': 'Terbol'},
        {'codigo': 'AMO-003', 'nombre': 'Amoxicilina 1g', 'precio': 5.50, 'stock': 20, 'lab': 'Bagó'},
        {'codigo': 'VIT-004', 'nombre': 'Vitamina C 1g', 'precio': 3.00, 'stock': 2, 'lab': 'Vita'},
        {'codigo': 'ASP-005', 'nombre': 'Aspirina 100mg', 'precio': 0.80, 'stock': 100, 'lab': 'Bayer'},
        {'codigo': 'OME-006', 'nombre': 'Omeprazol 20mg', 'precio': 4.20, 'stock': 4, 'lab': 'Terbol'},
        {'codigo': 'LOR-007', 'nombre': 'Loratadina 10mg', 'precio': 1.20, 'stock': 30, 'lab': 'Vita'},
    ]

    for p in productos_data:
        Producto.objects.get_or_create(
            codigo=p['codigo'],
            defaults={
                'nombre': p['nombre'],
                'precio': p['precio'],
                'stock': p['stock'],
                'laboratorio': p['lab']
            }
        )

    # Crear algunas ventas para hoy
    productos = list(Producto.objects.all())
    if not Venta.objects.exists():
        for i in range(5):
            venta = Venta.objects.create()
            # Agregar 1 o 2 productos aleatorios a cada venta
            for _ in range(random.randint(1, 2)):
                prod = random.choice(productos)
                cant = random.randint(1, 3)
                DetalleVenta.objects.create(
                    venta=venta,
                    producto=prod,
                    cantidad=cant,
                    precio_unitario=prod.precio
                )
        print("Ventas de prueba creadas")

if __name__ == "__main__":
    setup_roles()
    populate_data()
    print("¡Listo! Datos cargados correctamente.")
