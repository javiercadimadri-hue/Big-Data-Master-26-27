DROP TABLE IF EXISTS cierre_cobros_2026_t3
SELECT cl.cliente_id,cl.razon_social,SUM(co.importe) as importe_cobrado,CAST('30-09-2026' AS DATE) as fecha_foto
INTO cierre_cobros_2026_t3
FROM dbo.cobros as co 
INNER JOIN dbo.facturas as f
ON co.factura_id=f.factura_id
INNER JOIN dbo.clientes as cl
ON f.cliente_id=cl.cliente_id
WHERE co.fecha_cobro >='1-07-2026' AND co.fecha_cobro<='30-09-2026'
GROUP BY cl.cliente_id,cl.razon_social

SELECT * 
FROM cierre_cobros_2026_t3
order by importe_cobrado DESC