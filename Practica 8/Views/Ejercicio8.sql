CREATE OR ALTER VIEW dbo.vw_canciones_2026 AS
SELECT cancion_id,titulo,artista_id,genero_id,duracion_seg,fecha_lanzamiento
FROM dbo.canciones
WHERE fecha_lanzamiento >= '2026-01-01'
WITH CHECK OPTION;
GO
-- a)
UPDATE dbo.vw_canciones_2026 SET duracion_seg = 170 WHERE titulo = N'Humo Violeta';
