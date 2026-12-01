-- ====================================================================
-- Nuevos controles para 'silver.crm_cust_info'
-- ====================================================================

-- Check for Unwanted Spaces in First Name and Last Name
-- Expectation: No Results
SELECT 
    cst_firstname, 
    cst_lastname
FROM silver.crm_cust_info
WHERE cst_firstname != TRIM(cst_firstname) 
   OR cst_lastname != TRIM(cst_lastname);
-- Nota: Si quieres ser estricto con los espacios finales en SQL Server, 
-- puedes usar DATALENGTH(cst_firstname) != DATALENGTH(TRIM(cst_firstname))

-- Data Standardization & Consistency for Gender
-- Expectation: 'Male', 'Female', 'n/a'
SELECT DISTINCT 
    cst_gndr
FROM silver.crm_cust_info;


-- ====================================================================
-- Nuevos controles para 'silver.crm_sales_details'
-- ====================================================================

-- Check for Null Order Dates (Invalid dates in Bronze converted to NULL)
-- Expectation: 19 results
SELECT 
    *
FROM silver.crm_sales_details
WHERE sls_order_dt IS NULL;


-- ====================================================================
-- Nuevos controles de Integridad Referencial en Silver
-- ====================================================================

-- Check if clients in ERP exist in CRM (Source of truth)
-- Expectation: No results
SELECT cid 
FROM silver.erp_cust_az12
WHERE cid NOT IN (SELECT cst_key FROM silver.crm_cust_info)
UNION
SELECT cid 
FROM silver.erp_loc_a101
WHERE cid NOT IN (SELECT cst_key FROM silver.crm_cust_info);

-- Check for Product Categories in CRM without correspondence in ERP
-- Expectation: 1 result ('CO_PE')
SELECT DISTINCT 
    cat_id
FROM silver.crm_prd_info
WHERE cat_id NOT IN (SELECT id FROM silver.erp_px_cat_g1v2);