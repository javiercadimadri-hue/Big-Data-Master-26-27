SELECT 
    referencing_schema_name AS esquema,
    referencing_entity_name AS vista
FROM sys.dm_sql_referencing_entities('dbo.reproducciones', 'OBJECT')
WHERE referencing_entity_name LIKE 'vw_bi_%'
ORDER BY referencing_entity_name;