# Mapa de Navegación y Flujo de Usuario - Tienda de Celulares (Grupo 2)

Este documento describe la estructura de vistas y el flujo de navegación de la aplicación web para clientes y administradores.

## 1. Flujo Principal del Cliente (Tienda Pública)

1. **Inicio / Catálogo Principal (`/`)**
   - Visualización de teléfonos celulares disponibles en formato de cuadrícula responsive.
   - Barra de búsqueda por modelo y filtros laterales/superiores por **Categoría** (Gama Alta, Media, Entrada) y **Marca** (Samsung, Apple, Xiaomi, Motorola).
   - Botón rápido para ver detalles o agregar al carrito.

2. **Ficha Técnica de Producto (`/producto/<id>/`)**
   - Imagen del dispositivo, marca, categoría y modelo completo.
   - Especificaciones técnicas detalladas (pantalla, procesador, memoria RAM, almacenamiento, cámara).
   - Precio unitario y estado de disponibilidad en inventario (stock).
   - Selector de cantidad y botón **Agregar al carrito**.

3. **Carrito de Compras (`/carrito/`)**
   - Listado de productos seleccionados con cantidad, precio unitario y subtotal por línea.
   - Opciones para actualizar cantidades o eliminar ítems del carrito.
   - Cálculo del total general y botón **Proceder al pedido**.

4. **Registro y Confirmación de Pedido (`/pedido/checkout/`)**
   - Formulario con validaciones para registrar o confirmar datos del cliente (nombre completo, correo electrónico, teléfono y dirección de envío).
   - Resumen final de la orden antes de confirmar.
   - Al confirmar: se registra el pedido en estado pendiente, se guarda el detalle y se descuenta automáticamente el stock en inventario.

5. **Confirmación de Orden (`/pedido/confirmacion/<id>/`)**
   - Comprobante en pantalla con número de orden, estado actual, dirección de entrega y desglose de productos adquiridos.

---

## 2. Flujo del Panel Administrativo (`/admin-tienda/`)

1. **Gestión de Productos e Inventario (`/admin-tienda/productos/`)**
   - Listado tabular de todos los celulares registrados con su stock actual, precio y estado de disponibilidad.
   - Operaciones **CRUD**:
     - **Crear:** Formulario para registrar nuevos modelos con marca, categoría, especificaciones, precio, stock e imagen.
     - **Editar:** Actualización rápida de precios, especificaciones o reposición de inventario (stock).
     - **Eliminar / Desactivar:** Retirar equipos agotados o descontinuados del catálogo público.

2. **Gestión de Categorías y Marcas (`/admin-tienda/catalogos/`)**
   - Altas, edición y consulta de categorías y fabricantes disponibles en la tienda.

3. **Seguimiento de Pedidos (`/admin-tienda/pedidos/`)**
   - Consulta de órdenes registradas por los clientes y actualización de estado logístico (pendiente -> pagado -> enviado -> entregado / cancelado).

---

## 3. Diagrama de Navegación General

```text
[ Inicio / Catálogo ] ──► [ Ficha de Producto ] ──► [ Carrito de Compras ]
         │                                                   │
         ▼                                                   ▼
[ Panel Administrativo ]                         [ Registro de Pedido ]
   ├── CRUD Productos                                        │
   ├── Categorías / Marcas                                   ▼
   └── Gestión de Pedidos                        [ Confirmación de Orden ]
```
