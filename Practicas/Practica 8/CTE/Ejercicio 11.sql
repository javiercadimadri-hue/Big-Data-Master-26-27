WITH arbol AS (
    
    SELECT genero_id, nombre, genero_id AS raiz_id
    FROM dbo.generos
    WHERE nombre = N'Urbano'

    UNION ALL

    
    SELECT g.genero_id, g.nombre, a.raiz_id
    FROM dbo.generos AS g
    JOIN arbol AS a ON g.genero_padre_id = a.genero_id
)
SELECT c.titulo, a.nombre AS genero, ar.nombre AS artista
FROM arbol AS a
INNER JOIN dbo.canciones AS c ON c.genero_id = a.genero_id
INNER JOIN dbo.artistas AS ar ON ar.artista_id = c.artista_id
ORDER BY genero, c.titulo;