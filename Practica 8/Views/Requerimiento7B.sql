SELECT 
    referencing_schema_name AS esquema,
    referencing_entity_name AS vista
FROM sys.dm_sql_referencing_entities('dbo.vw_bi_hechos_reproduccion', 'OBJECT')
ORDER BY referencing_entity_name;