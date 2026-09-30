
ALTER TABLE dbo.playlists
ADD descripcion nvarchar(200) NULL;


ALTER TABLE dbo.playlists
ADD CONSTRAINT CK_playlists_nombre_min3 CHECK (LEN(nombre) >= 3);

SELECT COLUMN_NAME, DATA_TYPE, IS_NULLABLE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'playlists';