CREATE OR ALTER VIEW dbo.vw_reproducciones_validas
AS
SELECT reproduccion_id, usuario_id, cancion_id, fecha_hora,
       segundos_escuchados, dispositivo
FROM dbo.reproducciones
WHERE tipo_contenido = N'Canción'
  AND segundos_escuchados >= 30;
GO