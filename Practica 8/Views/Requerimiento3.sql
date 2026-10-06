CREATE OR ALTER VIEW dbo.vw_bi_kpi_genero_principal AS
SELECT 
    g.nombre AS genero_principal,
    COUNT(h.reproduccion_id) AS reproducciones_validas,
    COUNT(DISTINCT h.usuario_id) AS oyentes_distintos,
    -- Usamos ISNULL para que los géneros sin actividad muestren 0.0 en lugar de NULL
    ISNULL(CAST(SUM(h.segundos_escuchados) / 60.0 AS decimal(10,1)), 0.0) AS minutos
FROM dbo.generos AS g
-- Unimos con la vista de hechos del Requerimiento 1
LEFT JOIN dbo.vw_bi_hechos_reproduccion AS h 
    ON g.nombre = h.genero_principal
-- Filtramos la tabla géneros para quedarnos solo con los principales (los que no tienen padre)
-- IMPORTANTE: Cambia 'genero_padre_id' por el nombre real de tu columna que descubriste en el paso anterior
WHERE g.genero_padre_id IS NULL 
GROUP BY g.nombre;
GO