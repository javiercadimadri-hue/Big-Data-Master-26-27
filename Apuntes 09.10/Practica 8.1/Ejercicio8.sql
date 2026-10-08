-- Creamos la vista con el nombre exacto que pide el enunciado
CREATE OR ALTER VIEW dbo.vw_presupuesto_gastos AS

-- 1. Empezamos con la CTE sugerida para calcular el gasto real agrupado
WITH GastoRealCTE AS (
    SELECT 
        p.periodo_id,
        g.unidad_id,
        g.cuenta_id,
        SUM(g.importe) AS total_gasto
    FROM dbo.gastos AS g
    -- Usamos la técnica de la fecha que aprendimos antes para asignar el periodo al gasto
    INNER JOIN dbo.periodos AS p ON g.fecha BETWEEN p.fecha_inicio AND p.fecha_fin
    -- Agrupamos por los tres campos clave para tener un total limpio
    GROUP BY p.periodo_id, g.unidad_id, g.cuenta_id
)

-- 2. Consulta principal partiendo de los PRESUPUESTOS
SELECT 
    per.ejercicio, 
    per.trimestre, 
    u.nombre AS unidad, 
    c.nombre AS cuenta, 
    pres.importe AS presupuesto,
    -- Si no hay cruce en el LEFT JOIN, será NULL. ISNULL lo convierte en 0.
    ISNULL(gr.total_gasto, 0) AS gasto_real,
    -- Desviación = gasto real - presupuesto
    (ISNULL(gr.total_gasto, 0) - pres.importe) AS desviacion
FROM dbo.presupuestos AS pres
-- Unimos con periodos, unidades y cuentas para obtener los nombres y datos legibles
INNER JOIN dbo.periodos AS per ON pres.periodo_id = per.periodo_id
INNER JOIN dbo.unidades AS u ON pres.unidad_id = u.unidad_id
INNER JOIN dbo.cuentas AS c ON pres.cuenta_id = c.cuenta_id
-- LEFT JOIN con nuestra CTE: mantenemos todos los presupuestos, tengan o no gastos
LEFT JOIN GastoRealCTE AS gr ON pres.periodo_id = gr.periodo_id 
                             AND pres.unidad_id = gr.unidad_id 
                             AND pres.cuenta_id = gr.cuenta_id
-- Filtramos solo las cuentas que sean de tipo Gasto, como pide el enunciado
WHERE c.tipo = 'Gasto';
GO

-- Consulta de comprobación solicitada por el enunciado
SELECT unidad, cuenta, presupuesto, gasto_real, desviacion
FROM dbo.vw_presupuesto_gastos
WHERE ejercicio = 2026 
  AND trimestre = 3 
  AND gasto_real > (presupuesto + 5000)
ORDER BY desviacion DESC;