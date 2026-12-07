from django.db import models


class Categorias(models.Model):
    nombre = models.CharField(unique=True, max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    activa = models.BooleanField(default=True)

    class Meta:
        managed = False
        db_table = 'categorias'
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'

    def __str__(self):
        return self.nombre


class Marcas(models.Model):
    nombre = models.CharField(unique=True, max_length=100)
    pais_origen = models.CharField(max_length=80, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'marcas'
        verbose_name = 'Marca'
        verbose_name_plural = 'Marcas'

    def __str__(self):
        return self.nombre


class Productos(models.Model):
    categoria = models.ForeignKey(Categorias, models.DO_NOTHING)
    marca = models.ForeignKey(Marcas, models.DO_NOTHING)
    modelo = models.CharField(max_length=150)
    especificaciones = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    imagen_url = models.TextField(blank=True, null=True)
    disponible = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = False
        db_table = 'productos'
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'

    def __str__(self):
        return f"{self.marca.nombre} {self.modelo}"


class Clientes(models.Model):
    nombre_completo = models.CharField(max_length=150)
    correo = models.CharField(unique=True, max_length=150)
    telefono = models.CharField(max_length=25)
    direccion = models.TextField()
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = False
        db_table = 'clientes'
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'

    def __str__(self):
        return self.nombre_completo


class Carritos(models.Model):
    cliente = models.OneToOneField(Clientes, models.DO_NOTHING)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        managed = False
        db_table = 'carritos'
        verbose_name = 'Carrito'
        verbose_name_plural = 'Carritos'

    def __str__(self):
        return f"Carrito de {self.cliente.nombre_completo}"


class CarritoItems(models.Model):
    carrito = models.ForeignKey(Carritos, models.DO_NOTHING)
    producto = models.ForeignKey(Productos, models.DO_NOTHING)
    cantidad = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'carrito_items'
        unique_together = (('carrito', 'producto'),)
        verbose_name = 'Ítem de carrito'
        verbose_name_plural = 'Ítems de carrito'

    def __str__(self):
        return f"{self.cantidad}x {self.producto.modelo}"


class Pedidos(models.Model):
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('pagado', 'Pagado'),
        ('enviado', 'Enviado'),
        ('entregado', 'Entregado'),
        ('cancelado', 'Cancelado'),
    ]
    cliente = models.ForeignKey(Clientes, models.DO_NOTHING)
    fecha_pedido = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=30, choices=ESTADOS, default='pendiente')
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    direccion_envio = models.TextField()

    class Meta:
        managed = False
        db_table = 'pedidos'
        verbose_name = 'Pedido'
        verbose_name_plural = 'Pedidos'

    def __str__(self):
        return f"Pedido #{self.id} - {self.cliente.nombre_completo}"


class DetallePedidos(models.Model):
    pedido = models.ForeignKey(Pedidos, models.DO_NOTHING)
    producto = models.ForeignKey(Productos, models.DO_NOTHING)
    cantidad = models.IntegerField()
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'detalle_pedidos'
        verbose_name = 'Detalle de pedido'
        verbose_name_plural = 'Detalles de pedidos'

    def __str__(self):
        return f"Pedido #{self.pedido.id} - {self.producto.modelo}"