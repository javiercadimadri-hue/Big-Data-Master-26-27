DROP TABLE IF EXISTS dbo.facturas_2026_t3
GO 

SELECT f.factura_id,c.cliente_id,f.fecha_emision,fecha_vencimiento,f.importe
INTO dbo.facturas_2026_t3
FROM dbo.facturas as f
INNER JOIN dbo.clientes as c ON f.cliente_id=c.cliente_id
WHERE f.fecha_emision >='01-07-2026' AND f.fecha_emision <='01-10-2026'

SELECT COUNT(factura_id) as numero_facturas,SUM(importe) as importe_total,MIN(fecha_emision) as primera_emision,MAX(fecha_emision) as ultima_emision
FROM dbo.facturas_2026_t3