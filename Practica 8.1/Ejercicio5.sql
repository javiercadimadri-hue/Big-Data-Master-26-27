WITH facturas_t3 AS
(
SELECT factura_id,fecha_emision,importe,cliente_id
FROM dbo.facturas
WHERE fecha_emision>='01-07-26'AND
fecha_emision<='01-10-26'
),
enriquecidas AS(
	SELECT f.factura_id,f.fecha_emision,f.importe,c.pais,c.segmento
	FROM facturas_t3 as f INNER JOIN dbo.clientes as c
	ON f.cliente_id=c.cliente_id
),
por_segmento AS(
    SELECT pais,segmento,COUNT(factura_id) as total_facturas,SUM(importe) as importe
	FROM enriquecidas
	GROUP BY pais,segmento
	
)	

SELECT *
FROM por_segmento
WHERE importe>200000