DROP TABLE IF EXISTS #validas
GO

SELECT r.reproduccion_id,u.usuario_id,c.cancion_id,r.segundos_escuchados,r.dispositivo
INTO #validas
FROM dbo.reproducciones as r INNER JOIN 
dbo.canciones as c ON r.cancion_id=c.cancion_id
INNER JOIN dbo.usuarios as u ON u.usuario_id=r.usuario_id
WHERE r.segundos_escuchados >=30

/*
SELECT COUNT(reproduccion_id) as reproducciones_validas,
CAST(SUM(segundos_escuchados)/60 AS DECIMAL(6,1)) as minutos,
u.pais
FROM #validas AS v
INNER JOIN dbo.usuarios as u
ON v.usuario_id=u.usuario_id
GROUP BY u.pais
ORDER BY reproducciones_validas DESC
*/

/*
SELECT 
    c.titulo
FROM dbo.canciones AS c
LEFT JOIN #validas AS v ON c.cancion_id = v.cancion_id
WHERE v.reproduccion_id IS NULL
ORDER BY c.titulo ASC;
*/
SELECT 
    u.nombre_usuario AS usuario, 
    u.plan_suscripcion                      
FROM dbo.usuarios AS u
LEFT JOIN #validas AS v ON u.usuario_id = v.usuario_id
WHERE v.reproduccion_id IS NULL;