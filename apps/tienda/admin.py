from django.contrib import admin
from .models import (
    Categorias, Marcas, Productos, Clientes,
    Carritos, CarritoItems, Pedidos, DetallePedidos
)


@admin.register(Categorias)
class CategoriasAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'activa')
    search_fields = ('nombre',)


@admin.register(Marcas)
class MarcasAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'pais_origen')
    search_fields = ('nombre',)


@admin.register(Productos)
class ProductosAdmin(admin.ModelAdmin):
    list_display = ('id', 'marca', 'modelo', 'categoria', 'precio', 'stock', 'disponible')
    list_filter = ('categoria', 'marca', 'disponible')
    search_fields = ('modelo', 'especificaciones')


@admin.register(Clientes)
class ClientesAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre_completo', 'correo', 'telefono')
    search_fields = ('nombre_completo', 'correo')


@admin.register(Pedidos)
class PedidosAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'fecha_pedido', 'estado', 'total')
    list_filter = ('estado',)


admin.site.register(Carritos)
admin.site.register(CarritoItems)
admin.site.register(DetallePedidos)