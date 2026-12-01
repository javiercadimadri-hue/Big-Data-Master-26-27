WITH arbol AS (
    -- 1. Caso base: El CEO (nivel 0, sin jefe)
    SELECT empleado_id, nombre, puesto, jefe_id,
           0 AS nivel,
           CAST(nombre AS nvarchar(500)) AS ruta
    FROM dbo.empleados
    WHERE jefe_id IS NULL

    UNION ALL

   
    SELECT e.empleado_id, e.nombre, e.puesto, e.jefe_id,
           a.nivel + 1,
           CAST(a.ruta + N' > ' + e.nombre AS nvarchar(500))
    FROM dbo.empleados AS e
    JOIN arbol AS a ON e.jefe_id = a.empleado_id
)
-- 3. Consulta final ordenada por la ruta del organigrama
SELECT nombre, puesto, nivel, ruta
FROM arbol
ORDER BY ruta;