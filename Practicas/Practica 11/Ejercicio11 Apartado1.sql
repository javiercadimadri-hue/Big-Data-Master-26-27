USE master;
GO

INSERT INTO dbo.Stage_Ventas
    (VentaID, ClienteID, ClienteNombre, ProductoID, ProductoNombre, FechaVenta, Cantidad, FechaCarga, RecordSource)
VALUES
    (4, 'C02', N'Luis Pérez', 'P01', N'Teclado', '2026-10-03', 5, '2026-10-14T10:00:00', 'CRM');
GOS