import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.contrib.auth.models import Group, Permission, User
from django.contrib.contenttypes.models import ContentType
from django.apps import apps

def setup_roles():
    # Crear Grupos
    admin_group, _ = Group.objects.get_or_create(name='ADMIN')
    vendedor_group, _ = Group.objects.get_or_create(name='VENDEDOR')

    # Obtener permisos para Producto
    producto_ct = ContentType.objects.get_for_model(apps.get_model('inventory', 'Producto'))
    venta_ct = ContentType.objects.get_for_model(apps.get_model('inventory', 'Venta'))

    # ADMIN tiene todos los permisos
    admin_permissions = Permission.objects.filter(content_type__in=[producto_ct, venta_ct])
    admin_group.permissions.set(admin_permissions)

    # VENDEDOR solo puede ver productos y crear ventas
    vendedor_permissions = Permission.objects.filter(
        content_type__in=[producto_ct, venta_ct],
        codename__in=['view_producto', 'add_venta', 'view_venta', 'add_detalleventa', 'view_detalleventa']
    )
    vendedor_group.permissions.set(vendedor_permissions)

    # Crear Superusuario por defecto
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@farmabol.com', 'admin123')
        print("Superusuario 'admin' creado (password: admin123)")

    # Crear Vendedor por defecto
    if not User.objects.filter(username='vendedor').exists():
        vendedor = User.objects.create_user('vendedor', 'vendedor@farmabol.com', 'vendedor123')
        vendedor.groups.add(vendedor_group)
        print("Usuario 'vendedor' creado (password: vendedor123)")

if __name__ == "__main__":
    setup_roles()

if __name__ == "__main__":
    setup_roles()
