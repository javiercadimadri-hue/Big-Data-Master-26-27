CREATE OR ALTER VIEW dbo.vw_kpi_usuario AS
SELECT 
    u.usuario_id, 
    u.nombre_usuario,
    u.plan_suscripcion,
    u.pais,
    COUNT(v.reproduccion_id) AS reproducciones_validas,
    CAST(SUM(v.segundos_escuchados) / 60.0 AS decimal(6,1)) AS minutos,
   -- Se pone max para coger la fecha mas grande que por ende sera la ultima
   MAX(v.fecha_hora) AS ultima_reproduccion_valida
FROM dbo.usuarios AS u 
LEFT JOIN dbo.vw_reproducciones_validas AS v
    ON u.usuario_id = v.usuario_id
GROUP BY 
    u.usuario_id, 
    u.nombre_usuario, 
    u.plan_suscripcion, 
    u.pais; 
;
GO

SELECT *
FROM dbo.vw_kpi_usuario
WHERE plan_suscripcion='Premium' 
ORDER BY minutos DESC