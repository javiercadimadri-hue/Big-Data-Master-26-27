CREATE OR ALTER VIEW dbo.vw_organigrama AS
WITH cte_organigrama AS(
SELECT empleado_id ,nombre ,puesto,
0 as nivel,
CAST(nombre AS VARCHAR(MAX)) as ruta --aqui empieza la ruta con su nombre
									--ya que al poner jefe_id is null es un jefe de los grandes y 
									-- la ruta siempre empezara con el
FROM dbo.empleados
WHERE jefe_id IS NULL

UNION ALL
--Aqui se empieza la recursion
SELECT 
e.empleado_id, e.nombre , e.puesto,
a.nivel+1, -- Sumamos un nivel respecto al jefe
CAST(a.ruta + ' > '+e.nombre AS varchar(MAX)) -- Aqui concatenamos la ruta
FROM dbo.empleados as e
INNER JOIN cte_organigrama as a
ON e.jefe_id=a.empleado_id -- Aqui unimos siempre el jefe id como la tabla principal
						   -- Porque hacemos que busque los empleados cuyo jefe es el que hemos buscado antes
)

SELECT * FROM cte_organigrama

GO 

SELECT * 
FROM dbo.vw_organigrama
WHERE ruta LIKE '%Raúl Benet %'-- Con esto buscamos en la ruta a Raul benet
ORDER BY nombre;