
CREATE OR ALTER VIEW dbo.vw_catalogo_detalle
AS
SELECT 
    c.cancion_id AS identificador, 
    c.titulo, 
    a.nombre AS artista, 
    a.pais AS pais_artista, 
    g.nombre AS genero, 
    c.duracion_seg, 
    CAST(c.duracion_seg / 60.0 AS DECIMAL(10,1)) AS duracion_min
FROM dbo.canciones AS c
INNER JOIN dbo.artistas AS a 
    ON c.artista_id = a.artista_id -- Relación correcta: canción con su artista
INNER JOIN dbo.generos AS g 
    ON c.genero_id = g.genero_id;  -- Relación correcta: canción con su género
GO

SELECT titulo ,artista ,genero, duracion_seg,duracion_min
FROM dbo.vw_catalogo_detalle
WHERE pais_artista='ES'
