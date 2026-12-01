SELECT e.nombre AS nombre,e.puesto as puesto, COALESCE(j.nombre, '(sin jefe)') AS jefe
FROM dbo.empleados as e 
LEFT JOIN dbo.empleados as j ON e.jefe_id =j.empleado_id
ORDER BY e.empleado_id ASC