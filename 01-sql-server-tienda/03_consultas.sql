-- Consultas de análisis. Cada una responde una pregunta de negocio.
USE TiendaDB;
GO

-- 1) Ventas totales por mes
SELECT FORMAT(v.Fecha, 'yyyy-MM') AS Mes,
       SUM(d.Cantidad * d.PrecioUnit) AS TotalVentas
FROM Ventas v
JOIN DetalleVenta d ON d.IdVenta = v.IdVenta
GROUP BY FORMAT(v.Fecha, 'yyyy-MM')
ORDER BY Mes;

-- 2) Top 3 productos más vendidos (por unidades)
SELECT TOP 3 p.Nombre, SUM(d.Cantidad) AS Unidades
FROM DetalleVenta d
JOIN Productos p ON p.IdProducto = d.IdProducto
GROUP BY p.Nombre
ORDER BY Unidades DESC;

-- 3) Ingresos por categoría y su porcentaje del total
WITH PorCategoria AS (
    SELECT p.Categoria, SUM(d.Cantidad * d.PrecioUnit) AS Ingreso
    FROM DetalleVenta d
    JOIN Productos p ON p.IdProducto = d.IdProducto
    GROUP BY p.Categoria
)
SELECT Categoria,
       Ingreso,
       CAST(100.0 * Ingreso / SUM(Ingreso) OVER () AS DECIMAL(5,2)) AS Porcentaje
FROM PorCategoria
ORDER BY Ingreso DESC;

-- 4) Mejores clientes (gasto total y número de compras)
SELECT c.Nombre, c.Ciudad,
       COUNT(DISTINCT v.IdVenta) AS Compras,
       SUM(d.Cantidad * d.PrecioUnit) AS GastoTotal
FROM Clientes c
JOIN Ventas v ON v.IdCliente = c.IdCliente
JOIN DetalleVenta d ON d.IdVenta = v.IdVenta
GROUP BY c.Nombre, c.Ciudad
ORDER BY GastoTotal DESC;

-- 5) Ranking de clientes con función de ventana
SELECT c.Nombre,
       SUM(d.Cantidad * d.PrecioUnit) AS GastoTotal,
       RANK() OVER (ORDER BY SUM(d.Cantidad * d.PrecioUnit) DESC) AS Posicion
FROM Clientes c
JOIN Ventas v ON v.IdCliente = c.IdCliente
JOIN DetalleVenta d ON d.IdVenta = v.IdVenta
GROUP BY c.Nombre;

-- 6) Productos con stock bajo (alerta de reposición)
SELECT Nombre, Categoria, Stock
FROM Productos
WHERE Stock < 15
ORDER BY Stock;

-- 7) Clientes que nunca han comprado
SELECT c.Nombre
FROM Clientes c
LEFT JOIN Ventas v ON v.IdCliente = c.IdCliente
WHERE v.IdVenta IS NULL;
GO

-- 8) Vista reutilizable: detalle completo de ventas
CREATE OR ALTER VIEW vw_DetalleVentas AS
SELECT v.IdVenta, v.Fecha, c.Nombre AS Cliente, c.Ciudad,
       p.Nombre AS Producto, p.Categoria,
       d.Cantidad, d.PrecioUnit,
       d.Cantidad * d.PrecioUnit AS Subtotal
FROM Ventas v
JOIN Clientes c ON c.IdCliente = v.IdCliente
JOIN DetalleVenta d ON d.IdVenta = v.IdVenta
JOIN Productos p ON p.IdProducto = d.IdProducto;
GO

-- 9) Procedimiento almacenado: ventas de un rango de fechas
CREATE OR ALTER PROCEDURE sp_VentasPorRango
    @Desde DATE,
    @Hasta DATE
AS
BEGIN
    SET NOCOUNT ON;
    SELECT Fecha, Cliente, Producto, Cantidad, Subtotal
    FROM vw_DetalleVentas
    WHERE Fecha BETWEEN @Desde AND @Hasta
    ORDER BY Fecha;
END
GO

-- Prueba:
-- EXEC sp_VentasPorRango '2025-07-01', '2025-09-30';
