-- Insertar Categorías
INSERT INTO categorias (nombre, descripcion) VALUES
('Gama Alta', 'Teléfonos insignia con procesadores de última generación y cámaras profesionales'),
('Gama Media', 'Equipos equilibrados en rendimiento, batería y precio'),
('Gama Entrada', 'Dispositivos funcionales para uso diario y comunicación básica');

-- Insertar Marcas
INSERT INTO marcas (nombre, pais_origen) VALUES
('Samsung', 'Corea del Sur'),
('Apple', 'Estados Unidos'),
('Xiaomi', 'China'),
('Motorola', 'Estados Unidos');

-- Insertar Productos
INSERT INTO productos (categoria_id, marca_id, modelo, especificaciones, precio, stock, imagen_url) VALUES
(1, 1, 'Galaxy S24 Ultra 256GB', 'Pantalla AMOLED 6.8", Snapdragon 8 Gen 3, 12GB RAM, Cámara 200MP', 28500.00, 10, 'https://ejemplo.com/s24ultra.jpg'),
(1, 2, 'iPhone 15 Pro 128GB', 'Pantalla Super Retina XDR 6.1", Chip A17 Pro, Titanio Natural', 27900.00, 8, 'https://ejemplo.com/iphone15pro.jpg'),
(2, 3, 'Redmi Note 13 Pro+ 5G', 'Pantalla 6.67" 120Hz, Dimensity 7200-Ultra, 8GB RAM, 256GB', 9800.00, 15, 'https://ejemplo.com/redmi13pro.jpg'),
(3, 4, 'Moto G24 Power', 'Pantalla 6.56" 90Hz, Batería 6000mAh, 4GB RAM, 128GB', 4200.00, 20, 'https://ejemplo.com/motog24.jpg');

-- Insertar Clientes
INSERT INTO clientes (nombre_completo, correo, telefono, direccion) VALUES
('Carlos Mendoza', 'carlos.mendoza@correo.com', '9988-7766', 'Col. Palmira, Tegucigalpa'),
('Andrea López', 'andrea.lopez@correo.com', '8877-6655', 'Res. Las Uvas, Tegucigalpa');

-- Crear Carritos y agregar ítems
INSERT INTO carritos (cliente_id) VALUES (1), (2);

INSERT INTO carrito_items (carrito_id, producto_id, cantidad) VALUES
(1, 1, 1),
(1, 3, 2);

-- Registrar un Pedido y su Detalle
INSERT INTO pedidos (cliente_id, estado, total, direccion_envio) VALUES
(2, 'pagado', 27900.00, 'Res. Las Uvas, Bloque C, Casa 12, Tegucigalpa');

INSERT INTO detalle_pedidos (pedido_id, producto_id, cantidad, precio_unitario) VALUES
(1, 2, 1, 27900.00);