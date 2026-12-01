SELECT TOP (3) c.titulo, COUNT(*) AS reproducciones_validas
FROM ( SELECT cancion_id
	FROM dbo.reproducciones
	WHERE tipo_contenido ='Canción'
	AND segundos_escuchados >=30) as v
	INNER JOIN dbo.canciones as c
	ON v.cancion_id=c.cancion_id
	GROUP BY c.titulo
ORDER BY reproducciones_validas DESC, c.titulo;