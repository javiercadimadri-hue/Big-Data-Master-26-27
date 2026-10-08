-- Creamos la vista que funcionará como una tabla virtual unificada
CREATE VIEW dbo.vw_cuenta_resultados AS

	-- BLOQUE 1: Extracción y adaptación de los INGRESOS (Facturas)
	SELECT 
		p.ejercicio, 
		p.trimestre, 
		'Ingreso' AS tipo, -- Etiquetamos manualmente estas filas como 'Ingreso'
		c.nombre as cuenta, 
		f.importe
	FROM facturas as f
	-- Unimos con periodos para traducir la fecha exacta al trimestre correspondiente usando rangos
	INNER JOIN periodos as p ON f.fecha_emision BETWEEN p.fecha_inicio AND p.fecha_fin
	-- Unimos con cuentas para obtener el nombre en texto en lugar del ID numérico
	JOIN cuentas as c ON f.cuenta_id = c.cuenta_id
	
	-- Apilamos los resultados de arriba (ingresos) con los de abajo (gastos) en una sola tabla
	UNION ALL 
	
	-- BLOQUE 2: Extracción y adaptación de los GASTOS
	SELECT 
		p.ejercicio, 
		p.trimestre, 
		'Gasto' AS tipo, -- Etiquetamos manualmente estas filas como 'Gasto'
		c.nombre as cuenta, 
		g.importe
	FROM gastos as g
	-- Unimos con periodos usando la fecha del gasto para ubicarlo en su trimestre
	INNER JOIN periodos as p ON g.fecha BETWEEN p.fecha_inicio AND p.fecha_fin
	-- Unimos con cuentas para obtener el nombre del gasto
	INNER JOIN cuentas as c ON g.cuenta_id = c.cuenta_id

-- Separador de lotes: indica a SQL Server que aquí termina la creación de la vista
GO

-- Consulta final para comprobar los resultados totalizados
SELECT 
	trimestre,
	tipo,
	SUM(importe) as importe -- Sumamos todos los importes individuales
FROM dbo.vw_cuenta_resultados
-- Agrupamos por trimestre y tipo para colapsar los datos y poder usar la suma matemática
GROUP BY trimestre, tipo
-- Ordenamos el resultado final para que sea fácil de leer (primero trimestre, luego tipo)
ORDER BY trimestre, tipo;