DROP TABLE IF EXISTS #lote_unico
GO

SELECT DISTINCT *
INTO #lote_unico
FROM dbo.stg_cobros

DROP TABLE IF EXISTS #lote_valido
GO

SELECT u.*
INTO #lote_valido
FROM #lote_unico as u
 LEFT JOIN dbo.cobros AS c ON u.cobro_id = c.cobro_id
INNER JOIN dbo.facturas AS f ON u.factura_id = f.factura_id
WHERE c.cobro_id IS NULL AND u.importe > 0;

SELECT 'stg_cobros' as etapa,COUNT(*) as filas
FROM stg_cobros
UNION ALL
SELECT 
    '#lote_unico' AS etapa, 
    COUNT(*) AS filas
FROM #lote_unico

UNION ALL

SELECT 
    '#lote_valido' AS etapa, 
    COUNT(*) AS filas
FROM #lote_valido

ORDER BY filas DESC; 

SELECT *
FROM #lote_valido
ORDER BY cobro_id