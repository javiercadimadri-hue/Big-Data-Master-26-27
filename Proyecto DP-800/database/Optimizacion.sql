USE NexarDevPortal;
GO

-- Estado INICIAL (Antes de optimizar)
-- Si ejecutas esto, SQL Server tiene que escanear toda la tabla (Table Scan)
SELECT Ruta, DescripcionFuncional 
FROM EndpointsAPI 
WHERE MetodoHTTP = 'POST';
GO

-- OPTIMIZACIÓN: Creamos un índice no clúster específico para el método HTTP
CREATE NONCLUSTERED INDEX IX_Endpoints_MetodoHTTP 
ON EndpointsAPI (MetodoHTTP)
INCLUDE (Ruta, DescripcionFuncional);
GO

-- Estado FINAL (Después de optimizar)
-- Al ejecutar la misma consulta ahora, SQL Server usa el índice (Index Seek)
SELECT Ruta, DescripcionFuncional 
FROM EndpointsAPI 
WHERE MetodoHTTP = 'POST';
GO