from django.apps import apps
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.db.models.signals import post_migrate
from django.dispatch import receiver

from .models import Producto


@receiver(post_migrate)
def create_default_groups(sender, **kwargs):
    if sender.name != 'catalog':
        return

    content_type = ContentType.objects.get_for_model(Producto)
    roles = {
        'Administradores': ['add_producto', 'change_producto', 'delete_producto', 'view_producto'],
        'Editores': ['add_producto', 'change_producto', 'view_producto'],
        'Lectores': ['view_producto'],
    }

    for group_name, codenames in roles.items():
        group, _ = Group.objects.get_or_create(name=group_name)
        permissions = Permission.objects.filter(content_type=content_type, codename__in=codenames)
        group.permissions.set(permissions)
