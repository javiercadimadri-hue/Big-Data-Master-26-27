SELECT a.nombre as artista,c.titulo as titulo, g.nombre as genero
FROM dbo.artistas as a
INNER JOIN dbo.canciones as c
ON a.artista_id=c.artista_id
INNER JOIN dbo.generos AS g
ON c.genero_id=g.genero_id
WHERE a.pais='ES'
ORDER BY artista , titulo
