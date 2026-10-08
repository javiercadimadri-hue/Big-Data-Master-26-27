CREATE OR ALTER VIEW dbo.vw_bi_rendimiento_canciones AS
SELECT 
    c.titulo,
    a.nombre AS artista,
    c.fecha_lanzamiento,
    COUNT(r.reproduccion_id) AS reproducciones_totales,
    
    -- Contamos solo cuando los segundos escuchados son >= 30
    COUNT(CASE WHEN r.segundos_escuchados >= 30 THEN 1 END) AS reproducciones_validas,
    
    -- Contamos solo cuando los segundos escuchados son < 30
    COUNT(CASE WHEN r.segundos_escuchados < 30 THEN 1 END) AS saltos,
    
    -- Multiplicamos por 100.0 para sacar el porcentaje y forzar decimales.
    -- NULLIF(..., 0) convierte el divisor en NULL si es cero, haciendo que el resultado final sea NULL automáticamente.
    CAST(
        COUNT(CASE WHEN r.segundos_escuchados < 30 THEN 1 END) * 100.0 
        / NULLIF(COUNT(r.reproduccion_id), 0) 
    AS decimal(5,1)) AS tasa_salto

FROM dbo.canciones AS c
INNER JOIN dbo.artistas AS a 
    ON c.artista_id = a.artista_id
LEFT JOIN dbo.reproducciones AS r 
    ON c.cancion_id = r.cancion_id
GROUP BY 
    c.cancion_id,
    c.titulo,
    a.nombre,
    c.fecha_lanzamiento;
GO