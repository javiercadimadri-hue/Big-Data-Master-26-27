-- PASO 1: Crear la vista con los datos solicitados
CREATE OR ALTER VIEW dbo.vw_anuncios
AS
SELECT 
    reproduccion_id, -- O el nombre exacto que tenga la columna de identificador
    usuario_id,
    fecha_hora,      -- O el nombre exacto que tenga la columna de fecha y hora
    dispositivo
FROM dbo.reproducciones
WHERE tipo_contenido = 'Anuncio';
GO

SELECT dispositivo, 
    COUNT(*) AS anuncios, 
    COUNT(DISTINCT usuario_id) AS usuarios
FROM dbo.vw_anuncios
GROUP BY dispositivo
ORDER BY anuncios DESC,dispositivo DESC