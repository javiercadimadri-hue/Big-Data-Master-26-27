SELECT cst_id, COUNT(*) AS repeticiones
FROM bronze.crm_cust_info
GROUP BY cst_id
HAVING COUNT(*) > 1 OR cst_id IS NULL;
SELECT * FROM bronze.crm_cust_info WHERE cst_id = 29466 ORDER BY cst_create_date;
-- Espacios sobrantes en los textos
SELECT cst_firstname FROM bronze.crm_cust_info WHERE cst_firstname != TRIM(cst_firstname);  -- 15 filas
SELECT cst_lastname  FROM bronze.crm_cust_info WHERE cst_lastname  != TRIM(cst_lastname);   -- 17 filas

-- Valores distintos en columnas de baja cardinalidad
SELECT DISTINCT cst_marital_status FROM bronze.crm_cust_info;  -- M, S, NULL
SELECT DISTINCT cst_gndr           FROM bronze.crm_cust_info;  -- M, F, NULL

-- Espacios sobrantes en los textos
SELECT cst_firstname FROM bronze.crm_cust_info WHERE cst_firstname != TRIM(cst_firstname);  -- 15 filas
SELECT cst_lastname  FROM bronze.crm_cust_info WHERE cst_lastname  != TRIM(cst_lastname);   -- 17 filas

-- Valores distintos en columnas de baja cardinalidad
SELECT DISTINCT cst_marital_status FROM bronze.crm_cust_info;  -- M, S, NULL
SELECT DISTINCT cst_gndr           FROM bronze.crm_cust_info;  -- M, F, NULL
-- Espacios sobrantes en los textos
SELECT cst_firstname FROM bronze.crm_cust_info WHERE cst_firstname != TRIM(cst_firstname);  -- 15 filas
SELECT cst_lastname  FROM bronze.crm_cust_info WHERE cst_lastname  != TRIM(cst_lastname);   -- 17 filas

-- Valores distintos en columnas de baja cardinalidad
SELECT DISTINCT cst_marital_status FROM bronze.crm_cust_info;  -- M, S, NULL
SELECT DISTINCT cst_gndr           FROM bronze.crm_cust_info;  -- M, F, NULL
-- Extracto de scripts/silver/proc_load_silver.sql
TRUNCATE TABLE silver.crm_cust_info;
INSERT INTO silver.crm_cust_info (
    cst_id,
    cst_key,
    cst_firstname,
    cst_lastname,
    cst_marital_status,
    cst_gndr,
    cst_create_date
)
SELECT
    cst_id,
    cst_key,
    TRIM(cst_firstname) AS cst_firstname,
    TRIM(cst_lastname) AS cst_lastname,
    CASE
        WHEN UPPER(TRIM(cst_marital_status)) = 'S' THEN 'Single'
        WHEN UPPER(TRIM(cst_marital_status)) = 'M' THEN 'Married'
        ELSE 'n/a'
    END AS cst_marital_status, -- Normalize marital status values to readable format
    CASE
        WHEN UPPER(TRIM(cst_gndr)) = 'F' THEN 'Female'
        WHEN UPPER(TRIM(cst_gndr)) = 'M' THEN 'Male'
        ELSE 'n/a'
    END AS cst_gndr, -- Normalize gender values to readable format
    cst_create_date
FROM (
    SELECT
        *,
        ROW_NUMBER() OVER (PARTITION BY cst_id ORDER BY cst_create_date DESC) AS flag_last
    FROM bronze.crm_cust_info
    WHERE cst_id IS NOT NULL
) t
WHERE flag_last = 1; -- Select the most recent record per customer