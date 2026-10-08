-- 0. Recrear la tabla #validas_semana del Ejemplo 1
DROP TABLE IF EXISTS #validas_semana;
GO

SELECT 
    reproduccion_id, 
    usuario_id, 
    cancion_id, 
    segundos_escuchados
INTO #validas_semana
FROM dbo.stg_reproducciones_2209
WHERE segundos_escuchados >= 30; -- Pon aquí la condición exacta del Ejemplo 1
GO

-- 1. Declarar la variable de tabla y rellenar las tarifas
DECLARE @tarifas TABLE (
    plan_suscripcion NVARCHAR(50) PRIMARY KEY,
    euros_minuto DECIMAL(4,2)
);

INSERT INTO @tarifas (plan_suscripcion, euros_minuto)
VALUES 
    ('Premium', 0.08),
    ('Familiar', 0.08),
    ('Free', 0.02);

-- 2. Calcular los royalties
SELECT 
    u.plan_suscripcion,
    CAST(SUM(v.segundos_escuchados) / 60.0 AS DECIMAL(10,1)) AS minutos,
    t.euros_minuto,
    CAST((SUM(v.segundos_escuchados) / 60.0) * t.euros_minuto AS DECIMAL(10,2)) AS importe
FROM #validas_semana AS v
INNER JOIN dbo.usuarios AS u ON v.usuario_id = u.usuario_id
INNER JOIN @tarifas AS t ON u.plan_suscripcion = t.plan_suscripcion
GROUP BY 
    u.plan_suscripcion, 
    t.euros_minuto
ORDER BY importe DESC;