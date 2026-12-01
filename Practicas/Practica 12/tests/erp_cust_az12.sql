-- La clave no casa con el CRM
SELECT TOP 5 cid FROM bronze.erp_cust_az12;            -- NASAW00011000 ...

-- Fechas de nacimiento fuera de rango
SELECT bdate FROM bronze.erp_cust_az12
WHERE bdate < '1924-01-01' OR bdate > GETDATE();       -- Hay cumpleaños en 2042, 2050... e incluso 9999

-- Valores de género sin estandarizar
SELECT DISTINCT '[' + gen + ']' AS gen FROM bronze.erp_cust_az12;
-- [Male], [Female], [M], [F], [ ], NULL

-- Extracto de scripts/silver/proc_load_silver.sql
TRUNCATE TABLE silver.erp_cust_az12;
INSERT INTO silver.erp_cust_az12 (
    cid,
    bdate,
    gen
)
SELECT
    CASE
        WHEN cid LIKE 'NAS%' THEN SUBSTRING(cid, 4, LEN(cid)) -- Remove 'NAS' prefix if present
        ELSE cid
    END AS cid,
    CASE
        WHEN bdate > GETDATE() THEN NULL
        ELSE bdate
    END AS bdate, -- Set future birthdates to NULL
    CASE
        WHEN UPPER(TRIM(gen)) IN ('F', 'FEMALE') THEN 'Female'
        WHEN UPPER(TRIM(gen)) IN ('M', 'MALE') THEN 'Male'
        ELSE 'n/a'
    END AS gen -- Normalize gender values and handle unknown cases
FROM bronze.erp_cust_az12;

SELECT cid FROM silver.erp_cust_az12
WHERE cid NOT IN (SELECT cst_key FROM silver.crm_cust_info);   -- 0 filas