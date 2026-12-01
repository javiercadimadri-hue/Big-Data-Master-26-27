SELECT referencing_schema_name, referencing_entity_name
FROM sys.dm_sql_referencing_entities('dbo.artistas', 'OBJECT')
ORDER BY referencing_entity_name;