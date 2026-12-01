CREATE OR ALTER VIEW dbo.vw_catalogo_canciones
WITH SCHEMABINDING
AS
SELECT cancion_id, titulo FROM canciones;
GO