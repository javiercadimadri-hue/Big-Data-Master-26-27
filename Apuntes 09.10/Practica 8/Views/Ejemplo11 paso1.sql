CREATE OR ALTER VIEW dbo.vw_catalogo_canciones
WITH SCHEMABINDING
AS
SELECT * FROM dbo.canciones;
GO