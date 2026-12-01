-- ====================================================================
-- Nuevos controles para 'gold.dim_products'
-- ====================================================================

SELECT 
    product_number,
    product_name,
    category_id,
    category
FROM gold.dim_products
WHERE category IS NULL;