SELECT f.factura_id , c.razon_social,f.fecha_emision,f.importe
FROM dbo.facturas as f
INNER JOIN clientes as c ON f.cliente_id = c.cliente_id
WHERE importe>(SELECT 2*(AVG(importe))
				FROM facturas)
ORDER BY importe DESC
