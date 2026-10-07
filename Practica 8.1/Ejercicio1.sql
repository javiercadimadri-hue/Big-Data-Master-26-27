SELECT 
f.factura_id, f.fecha_emision, c.razon_social,c.pais,u.nombre as unidad,cu.nombre as cuenta, f.importe
FROM dbo.facturas as f 
INNER JOIN dbo.clientes as c
ON f.cliente_id=c.cliente_id
INNER JOIN dbo.cuentas as cu
ON cu.cuenta_id=f.cuenta_id
INNER JOIN dbo.unidades as u
ON u.unidad_id=f.unidad_id
WHERE fecha_emision >='2026-07-01' AND
fecha_emision<='2026-10-01' AND
c.pais <> 'ES' AND
f.importe>=80000

ORDER BY f.importe DESC