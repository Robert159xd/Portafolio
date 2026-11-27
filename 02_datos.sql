-- Datos de ejemplo (ficticios). Ejecutar después del esquema.
USE TiendaDB;
GO

INSERT INTO Clientes (Nombre, Ciudad, FechaAlta) VALUES
(N'Ana Torres',   N'Chachapoyas', '2025-01-10'),
(N'Luis Pérez',   N'Chachapoyas', '2025-02-05'),
(N'María Rojas',  N'Bagua',       '2025-03-12'),
(N'Carlos Díaz',  N'Lima',        '2025-04-01'),
(N'Rosa Vargas',  N'Chiclayo',    '2025-05-20');

INSERT INTO Productos (Nombre, Categoria, Precio, Stock) VALUES
(N'Laptop 14"',         N'Computo',     2100.00, 8),
(N'Mouse inalámbrico',  N'Accesorios',    45.00, 60),
(N'Teclado mecánico',   N'Accesorios',   180.00, 25),
(N'Monitor 24"',        N'Computo',      650.00, 12),
(N'Router WiFi 6',      N'Redes',        320.00, 15),
(N'Cable UTP Cat6 (m)', N'Redes',          2.50, 500);

INSERT INTO Ventas (IdCliente, Fecha) VALUES
(1,'2025-06-03'),(2,'2025-06-15'),(3,'2025-07-02'),
(1,'2025-07-20'),(4,'2025-08-11'),(5,'2025-08-25'),
(2,'2025-09-09'),(3,'2025-10-14');

INSERT INTO DetalleVenta (IdVenta, IdProducto, Cantidad, PrecioUnit) VALUES
(1,1,1,2100.00),(1,2,2,45.00),
(2,3,1,180.00),
(3,4,2,650.00),(3,6,40,2.50),
(4,5,1,320.00),(4,2,1,45.00),
(5,1,1,2100.00),
(6,5,2,320.00),(6,6,100,2.50),
(7,3,1,180.00),(7,2,3,45.00),
(8,4,1,650.00);
GO
