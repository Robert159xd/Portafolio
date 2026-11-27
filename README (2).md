# Base de datos de una tienda (SQL Server)

Proyecto de práctica con **SQL Server 2022**: modelo relacional de una tienda de tecnología y consultas de análisis de ventas.

## Qué incluye
- `01_esquema.sql`: creación de la base `TiendaDB` con 4 tablas, claves foráneas, restricciones `CHECK` e índices.
- `02_datos.sql`: datos de ejemplo (ficticios).
- `03_consultas.sql`: 7 consultas de análisis, una vista y un procedimiento almacenado.

## Conceptos que practiqué
`JOIN`, `GROUP BY`, CTE, funciones de ventana (`RANK`, `SUM OVER`), vistas, procedimientos almacenados, índices.

## Cómo ejecutarlo
1. Abre SQL Server Management Studio (SSMS).
2. Ejecuta los scripts en orden: `01` → `02` → `03`.

## Modelo de datos
`Clientes` 1—N `Ventas` 1—N `DetalleVenta` N—1 `Productos`
