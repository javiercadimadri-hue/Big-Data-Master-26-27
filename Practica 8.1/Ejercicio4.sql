WITH CTE AS(
SELECT f.factura_id,cl.razon_social,f.importe as importe,c.importe as cobrado, (f.importe-c.importe) as pendiente
FROM dbo.facturas as f
INNER JOIN dbo.cobros as c
ON f.factura_id=c.factura_id
INNER JOIN dbo.clientes as cl
ON cl.cliente_id=f.cliente_id
WHERE f.importe > c.importe
)

SELECT factura_id,razon_social,importe,cobrado,pendiente
FROM CTE
ORDER BY pendiente DESC,factura_id DESC
