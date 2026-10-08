SELECT g.nombre as genero, COUNT(*) AS reproducciones,CAST(SUM(v.segundos_escuchados)/60.0 AS decimal(6,1)) AS minutos
FROM (SELECT cancion_id, segundos_escuchados
	  FROM dbo.reproducciones
	  WHERE tipo_contenido='Canción'
	  AND segundos_escuchados>=30) as v
	  INNER JOIN dbo.canciones as c
	  ON v.cancion_id=c.cancion_id
	  INNER JOIN dbo.generos as g
	  ON g.genero_id=c.genero_id
GROUP BY g.nombre
ORDER BY minutos DESC, genero;