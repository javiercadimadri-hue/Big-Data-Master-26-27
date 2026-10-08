WITH empleadosCTE AS(
	
	SELECT empleado_id, nombre , puesto , 0 as nivel
	FROM empleados
	WHERE nombre='Álvaro Montes' 

	UNION ALL

	SELECT e.empleado_id , e.nombre,e.puesto,ec.nivel+1
	FROM empleados as e
	INNER JOIN empleadosCTE as ec
	ON e.jefe_id=ec.empleado_id

)


SELECT nombre,puesto,nivel
FROM empleadosCTE
WHERE nivel>0