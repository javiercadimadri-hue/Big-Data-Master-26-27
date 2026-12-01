CREATE OR ALTER VIEW dbo.vw_bi_kpi_diario AS
SELECT 
    fecha AS dia,
    COUNT(reproduccion_id) AS reproducciones_validas, -- Faltaba esta columna
    COUNT(DISTINCT usuario_id) AS oyentes_distintos,  -- Alias añadido
    CAST(SUM(segundos_escuchados) / 60.0 AS decimal(10,1)) AS minutos_escuchados -- Alias añadido y /60.0
FROM dbo.vw_bi_hechos_reproduccion
GROUP BY fecha; -- Reemplaza al DISTINCT
GO