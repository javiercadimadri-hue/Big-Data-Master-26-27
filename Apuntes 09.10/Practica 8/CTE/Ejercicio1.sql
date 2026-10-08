SELECT titulo , duracion_seg
FROM dbo.canciones 
WHERE duracion_seg>(SELECT MAX(duracion_seg)
					FROM dbo.canciones as c
					INNER JOIN dbo.artistas as a
					ON c.artista_id = a.artista_id
					WHERE a.nombre='Luna Roja')
ORDER BY duracion_seg DESC;