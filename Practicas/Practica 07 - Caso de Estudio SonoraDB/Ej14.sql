SELECT 
    reproduccion_id,
    CAST(fecha_hora AS date) AS fecha,
    CAST(fecha_hora AS time(0)) AS hora,
    segundos_escuchados
FROM dbo.reproducciones
WHERE usuario_id = 3
ORDER BY fecha ASC, hora ASC;