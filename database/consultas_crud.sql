-- 1. SELECT: Consultar el catálogo completo uniendo marca y categoría
SELECT 
    p.id,
    m.nombre AS marca,
    p.modelo,
    c.nombre AS categoria,
    p.precio,
    p.stock
FROM productos p
INNER JOIN marcas m ON p.marca_id = m.id
INNER JOIN categorias c ON p.categoria_id = c.id
ORDER BY p.precio DESC;

-- 2. INSERT: Registrar un nuevo producto en el catálogo
INSERT INTO productos (categoria_id, marca_id, modelo, especificaciones, precio, stock)
VALUES (2, 1, 'Galaxy A55 5G 256GB', 'Pantalla Super AMOLED 6.6", Exynos 1480, 8GB RAM', 11500.00, 12);

-- 3. UPDATE: Descontar stock tras venta y actualizar estado del pedido
UPDATE productos 
SET stock = stock - 1 
WHERE id = 2;

UPDATE pedidos 
SET estado = 'enviado' 
WHERE id = 1;

-- 4. DELETE: Eliminar un producto específico del carrito de compras
DELETE FROM carrito_items 
WHERE carrito_id = 1 AND producto_id = 3;