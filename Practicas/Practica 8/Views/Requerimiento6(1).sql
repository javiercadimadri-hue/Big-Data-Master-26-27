CREATE OR ALTER VIEW dbo.vw_bi_consumo_pais_plan
WITH SCHEMABINDING
AS
SELECT 
    u.pais,
    u.plan_suscripcion,
    COUNT_BIG(r.reproduccion_id) AS reproducciones_validas,
    CAST(SUM(r.segundos_escuchados) / 60.0 AS decimal(12,1)) AS minutos
FROM dbo.usuarios AS u
INNER JOIN dbo.reproducciones AS r 
    ON u.usuario_id = r.usuario_id
WHERE r.segundos_escuchados >= 30 
  AND r.tipo_contenido = N'Canción'
GROUP BY 
    u.pais,
    u.plan_suscripcion;
GO