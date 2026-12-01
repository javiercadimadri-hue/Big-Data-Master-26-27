WITH arbol AS (

    SELECT empleado_id, nombre, puesto, jefe_id,
           0 AS nivel
    FROM dbo.empleados
    WHERE nombre = N'Tomás Vidal'

    UNION ALL


    SELECT e.empleado_id, e.nombre, e.puesto, e.jefe_id,
           a.nivel + 1
    FROM dbo.empleados AS e
    JOIN arbol AS a ON e.jefe_id = a.empleado_id
)

SELECT nombre, puesto, nivel
FROM arbol
WHERE nivel > 0
ORDER BY nivel, nombre;