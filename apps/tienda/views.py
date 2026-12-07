from decimal import Decimal
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db import transaction
from django.db.models import Q
from .models import Productos, Categorias, Marcas, Clientes, Pedidos, DetallePedidos


def catalogo(request):
    productos = Productos.objects.filter(disponible=True).select_related('marca', 'categoria')
    categorias = Categorias.objects.filter(activa=True)
    marcas = Marcas.objects.all()

    q = request.GET.get('q', '').strip()
    categoria_id = request.GET.get('categoria', '')
    marca_id = request.GET.get('marca', '')

    if q:
        productos = productos.filter(Q(modelo__icontains=q) | Q(especificaciones__icontains=q))
    if categoria_id:
        productos = productos.filter(categoria_id=categoria_id)
    if marca_id:
        productos = productos.filter(marca_id=marca_id)

    return render(request, 'tienda/catalogo.html', {
        'productos': productos,
        'categorias': categorias,
        'marcas': marcas,
        'q': q,
        'categoria_seleccionada': categoria_id,
        'marca_seleccionada': marca_id,
    })


def detalle_producto(request, producto_id):
    producto = get_object_or_404(Productos.objects.select_related('marca', 'categoria'), id=producto_id)
    return render(request, 'tienda/detalle_producto.html', {'producto': producto})


def agregar_carrito(request, producto_id):
    producto = get_object_or_404(Productos, id=producto_id, disponible=True)
    carrito = request.session.get('carrito', {})
    prod_key = str(producto.id)
    cantidad_actual = carrito.get(prod_key, 0)

    if cantidad_actual + 1 > producto.stock:
        messages.error(request, f'No hay suficiente stock de {producto.modelo} (disponible: {producto.stock}).')
    else:
        carrito[prod_key] = cantidad_actual + 1
        request.session['carrito'] = carrito
        messages.success(request, f'{producto.marca.nombre} {producto.modelo} agregado al carrito.')

    return redirect('ver_carrito')


def ver_carrito(request):
    carrito = request.session.get('carrito', {})
    items = []
    total = Decimal('0.00')

    for prod_id, cantidad in carrito.items():
        producto = Productos.objects.filter(id=prod_id).select_related('marca').first()
        if producto:
            subtotal = producto.precio * cantidad
            total += subtotal
            items.append({
                'producto': producto,
                'cantidad': cantidad,
                'subtotal': subtotal,
            })

    return render(request, 'tienda/carrito.html', {'items': items, 'total': total})


def eliminar_carrito(request, item_id):
    carrito = request.session.get('carrito', {})
    prod_key = str(item_id)
    if prod_key in carrito:
        del carrito[prod_key]
        request.session['carrito'] = carrito
        messages.info(request, 'Producto eliminado del carrito.')
    return redirect('ver_carrito')


@transaction.atomic
def confirmar_pedido(request):
    carrito = request.session.get('carrito', {})
    if not carrito:
        messages.warning(request, 'Tu carrito está vacío.')
        return redirect('catalogo')

    if request.method == 'POST':
        nombre = request.POST.get('nombre_completo', '').strip()
        correo = request.POST.get('correo', '').strip()
        telefono = request.POST.get('telefono', '').strip()
        direccion = request.POST.get('direccion', '').strip()

        if not all([nombre, correo, telefono, direccion]):
            messages.error(request, 'Todos los campos son obligatorios.')
            return render(request, 'tienda/confirmar_pedido.html')

        cliente, _ = Clientes.objects.update_or_create(
            correo=correo,
            defaults={
                'nombre_completo': nombre,
                'telefono': telefono,
                'direccion': direccion,
            }
        )

        total = Decimal('0.00')
        lineas = []
        for prod_id, cantidad in carrito.items():
            producto = Productos.objects.select_for_update().get(id=prod_id)
            if producto.stock < cantidad:
                messages.error(request, f'Stock insuficiente para {producto.modelo}.')
                return redirect('ver_carrito')
            subtotal = producto.precio * cantidad
            total += subtotal
            lineas.append((producto, cantidad, producto.precio))

        pedido = Pedidos.objects.create(
            cliente=cliente,
            estado='pendiente',
            total=total,
            direccion_envio=direccion,
        )

        for producto, cantidad, precio_unit in lineas:
            DetallePedidos.objects.create(
                pedido=pedido,
                producto=producto,
                cantidad=cantidad,
                precio_unitario=precio_unit,
            )
            producto.stock -= cantidad
            if producto.stock == 0:
                producto.disponible = False
            producto.save()

        request.session['carrito'] = {}
        return redirect('pedido_exito', pedido_id=pedido.id)

    return render(request, 'tienda/confirmar_pedido.html')


def pedido_exito(request, pedido_id):
    pedido = get_object_or_404(Pedidos.objects.select_related('cliente'), id=pedido_id)
    detalles = DetallePedidos.objects.filter(pedido=pedido).select_related('producto', 'producto__marca')
    return render(request, 'tienda/pedido_exito.html', {'pedido': pedido, 'detalles': detalles})