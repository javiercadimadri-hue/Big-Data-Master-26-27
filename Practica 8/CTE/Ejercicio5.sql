SELECT u.nombre_usuario	, COUNT (v.reproduccion_id) as reproducciones_validas
FROM (SELECT reproduccion_id,usuario_id
	  FROM dbo.reproducciones
	  WHERE segundos_escuchados >=30) AS v
	  INNER JOIN dbo.usuarios as u
	  ON v.usuario_id=u.usuario_id
GROUP BY u.nombre_usuario
HAVING COUNT(v.reproduccion_id)>=4
ORDER BY nombre_usuario
