SELECT c.cancion_id,c.fecha_lanzamiento,c.titulo,a.nombre as artista
INTO #lanzamientos_2026
FROM dbo.canciones as c
INNER JOIN dbo.artistas as a
ON c.artista_id=a.artista_id
WHERE c.fecha_lanzamiento BETWEEN '01-01-2026' AND '31-12-2026'

SELECT COUNT(cancion_id) as lanzamientos,artista
FROM #lanzamientos_2026
GROUP BY artista
ORDER BY lanzamientos DESC, artista