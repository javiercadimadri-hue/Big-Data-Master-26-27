SELECT 
    u.nombre_usuario,
    COUNT(r.reproduccion_id) AS reproducciones,
    SUM(r.segundos_escuchados) AS segundos
FROM dbo.usuarios u
INNER JOIN dbo.reproducciones r ON u.usuario_id = r.usuario_id
WHERE r.tipo_contenido = 'Canción'
GROUP BY u.nombre_usuario
HAVING COUNT(r.reproduccion_id) > 3 AND SUM(r.segundos_escuchados) > 800
ORDER BY segundos DESC;