CREATE OR ALTER VIEW dbo.vw_canciones_ordenadas
AS
SELECT titulo, duracion_seg
FROM dbo.canciones
ORDER BY duracion_seg DESC;
GO