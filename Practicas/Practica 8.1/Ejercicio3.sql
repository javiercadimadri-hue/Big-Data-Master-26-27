SELECT metodo,COUNT(*) as cobros, SUM(importe) as importe_cobrado
FROM dbo.cobros
WHERE factura_id IN(SELECT factura_id
					FROM dbo.facturas
					WHERE cliente_id IN (SELECT cliente_id
										 FROM clientes
										 WHERE gestor_id IN(SELECT empleado_id
															 FROM empleados
															 WHERE puesto='Comercial')))
GROUP BY metodo