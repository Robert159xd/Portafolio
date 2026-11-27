-- Proyecto 1: Base de datos de una tienda (SQL Server 2022)
-- Ejecutar primero este script.

IF DB_ID('TiendaDB') IS NOT NULL
BEGIN
    ALTER DATABASE TiendaDB SET SINGLE_USER WITH ROLLBACK IMMEDIATE;
    DROP DATABASE TiendaDB;
END
GO

CREATE DATABASE TiendaDB;
GO
USE TiendaDB;
GO

CREATE TABLE Clientes (
    IdCliente   INT IDENTITY(1,1) PRIMARY KEY,
    Nombre      NVARCHAR(100) NOT NULL,
    Ciudad      NVARCHAR(60)  NOT NULL,
    FechaAlta   DATE          NOT NULL DEFAULT GETDATE()
);

CREATE TABLE Productos (
    IdProducto  INT IDENTITY(1,1) PRIMARY KEY,
    Nombre      NVARCHAR(100)  NOT NULL,
    Categoria   NVARCHAR(50)   NOT NULL,
    Precio      DECIMAL(10,2)  NOT NULL CHECK (Precio > 0),
    Stock       INT            NOT NULL DEFAULT 0 CHECK (Stock >= 0)
);

CREATE TABLE Ventas (
    IdVenta     INT IDENTITY(1,1) PRIMARY KEY,
    IdCliente   INT  NOT NULL REFERENCES Clientes(IdCliente),
    Fecha       DATE NOT NULL
);

CREATE TABLE DetalleVenta (
    IdDetalle   INT IDENTITY(1,1) PRIMARY KEY,
    IdVenta     INT NOT NULL REFERENCES Ventas(IdVenta),
    IdProducto  INT NOT NULL REFERENCES Productos(IdProducto),
    Cantidad    INT NOT NULL CHECK (Cantidad > 0),
    PrecioUnit  DECIMAL(10,2) NOT NULL
);
GO

CREATE INDEX IX_Ventas_Fecha ON Ventas(Fecha);
CREATE INDEX IX_Detalle_Producto ON DetalleVenta(IdProducto);
GO
