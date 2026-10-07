WITH  unidadesCTE as(
	SELECT unidad_id , nombre ,tipo,
	0 as nivel, CAST(nombre AS VARCHAR(MAX)) as raiz
	FROM unidades
	WHERE unidad_padre_id IS NULL
	
	UNION ALL
	SELECT u.unidad_id,u.nombre,u.tipo,
	nivel+1,
	CAST(uc.raiz+' > '+u.nombre AS VARCHAR(MAX)) as raiz
	FROM unidades as u
	INNER JOIN unidadesCTE as uc
	ON u.unidad_padre_id=uc.unidad_id
)

SELECT unidad_id,nombre,tipo,nivel,raiz
FROM unidadesCTE
ORDER BY raiz