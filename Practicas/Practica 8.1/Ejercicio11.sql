DROP TABLE IF EXISTS dbo.facturas_enriquecidas
GO 
SELECT f.factura_id,c.razon_social,c.pais,f.fecha_emision,f.importe ,
ISNULL(SUM(co.importe), 0) as cobrado,
(f.importe-ISNULL(SUM(co.importe), 0)) AS pendiente,
CASE 
	WHEN ISNULL(SUM(co.importe), 0)=0 THEN 'Sin cobro'
	WHEN ISNULL(SUM(co.importe), 0)>0 AND f.importe>SUM(co.importe) THEN 'Cobro Parcial'
	WHEN (f.importe - ISNULL(SUM(co.importe), 0)) <= 0 THEN 'Cobrada'
END AS estado_cobro
	INTO dbo.facturas_enriquecidas
FROM dbo.facturas as f INNER JOIN dbo.clientes as c
ON f.cliente_id = c.cliente_id 
LEFT JOIN dbo.cobros as co
ON f.factura_id=co.factura_id
GROUP BY  f.factura_id,c.razon_social,c.pais,f.fecha_emision,f.importe

SELECT estado_cobro, COUNT(factura_id) as numero_facturas,SUM(importe) as importe , SUM(pendiente) as pendiente
FROM dbo.facturas_enriquecidas
GROUP BY estado_cobro
ORDER BY numero_facturas DESC