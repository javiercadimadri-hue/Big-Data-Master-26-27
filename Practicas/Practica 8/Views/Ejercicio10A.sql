CREATE OR ALTER VIEW dbo.vw_artistas_ficha
WITH SCHEMABINDING
AS
SELECT a.artista_id,a.nombre as artista,a.pais, g.nombre as genero
FROM dbo.artistas AS a
JOIN dbo.generos AS g ON g.genero_id = a.genero_id;