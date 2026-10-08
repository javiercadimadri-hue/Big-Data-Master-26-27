DROP TABLE IF EXISTS #cobros_t3

SELECT co.cobro_id,c.razon_social,co.fecha_cobro,co.importe,metodo
INTO #cobros_t3
FROM dbo.cobros as co
INNER JOIN dbo.facturas as f
ON co.factura_id =f.factura_id
INNER JOIN dbo.clientes as c
ON f.cliente_id = c.cliente_id
WHERE co.fecha_cobro >='01-07-2026' AND co.fecha_cobro <='01-10-2026'

SELECT metodo, COUNT(cobro_id) as cobros,SUM(importe) as importe_cobrado
FROM #cobros_t3
GROUP BY metodo
ORDER BY importe_cobrado DESC

SELECT TOP(3) razon_social, SUM(importe) as importe_cobrado
FROM #cobros_t3 
GROUP BY razon_social
ORDER BY importe_cobrado DESC