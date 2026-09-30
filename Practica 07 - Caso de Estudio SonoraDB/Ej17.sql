SELECT 
    dispositivo,
    COUNT(*) AS reproducciones,
    SUM(segundos_escuchados) AS segundos,
    CAST(SUM(segundos_escuchados) / 60.0 AS DECIMAL(10,1)) AS minutos
FROM dbo.reproducciones
GROUP BY dispositivo
ORDER BY reproducciones DESC;