CREATE OR ALTER VIEW dbo.vw_riesgo_cliente AS

-- 1. Primera CTE: calculamos el total cobrado por cada factura
WITH importe_cobrado AS (
    SELECT 
        f.factura_id, 
        ISNULL(SUM(c.importe), 0) AS cobrado
    FROM dbo.facturas AS f 
    -- LEFT JOIN porque puede haber facturas que aún no tengan ningún cobro
    LEFT JOIN dbo.cobros AS c ON f.factura_id = c.factura_id
    GROUP BY f.factura_id
),

-- 2. Segunda CTE: calculamos el saldo pendiente de cada factura
saldo_pendiente AS (
    SELECT 
        f.factura_id, 
        f.cliente_id,
        f.fecha_vencimiento,
        -- Restamos el importe de la factura menos lo que ya se ha cobrado
        (f.importe - ic.cobrado) AS saldo_pendiente
    FROM importe_cobrado AS ic
    INNER JOIN dbo.facturas AS f ON f.factura_id = ic.factura_id
)

-- 3. Consulta principal: juntamos con los clientes para obtener los totales
SELECT 
    cl.cliente_id, 
    cl.razon_social, 
    cl.rating, 
    cl.limite_credito, 
    
    -- exposicion: suma de todos los saldos pendientes (0 si no tiene)
    ISNULL(SUM(sp.saldo_pendiente), 0) AS exposicion,
    
    -- saldo_vencido: suma solo de las facturas cuya fecha de vencimiento ya pasó
    -- (Nota: usamos GETDATE() como fecha de corte actual. Si el ejercicio asume una fecha fija, cámbiala aquí)
    ISNULL(SUM(CASE WHEN sp.fecha_vencimiento < GETDATE() THEN sp.saldo_pendiente ELSE 0 END), 0) AS saldo_vencido
    
FROM dbo.clientes AS cl
-- LEFT JOIN vital: esto garantiza que salgan los clientes sin facturas
LEFT JOIN saldo_pendiente AS sp ON cl.cliente_id = sp.cliente_id
GROUP BY 
    cl.cliente_id, 
    cl.razon_social, 
    cl.rating, 
    cl.limite_credito;
GO
SELECT 
    razon_social, 
    rating, 
    limite_credito, 
    exposicion, 
    saldo_vencido
FROM dbo.vw_riesgo_cliente
WHERE exposicion > limite_credito
ORDER BY exposicion DESC;