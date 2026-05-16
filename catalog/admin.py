from django.contrib import admin
from .models import Producto

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'usuario', 'precio', 'stock', 'fecha_creacion')
    list_filter = ('usuario', 'fecha_creacion')
    search_fields = ('nombre', 'descripcion', 'usuario__username')
