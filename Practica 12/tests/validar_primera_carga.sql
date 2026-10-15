-- ¿Llegaron todas las filas?
SELECT COUNT(*) AS filas FROM bronze.crm_cust_info;   -- Esperado: 18494

-- ¿Cada valor está en su columna? Revisa visualmente las primeras filas
SELECT TOP 10 * FROM bronze.crm_cust_info;