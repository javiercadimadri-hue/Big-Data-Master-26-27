
IF OBJECT_ID('dbo.playlist_canciones', 'U') IS NOT NULL
    DROP TABLE dbo.playlist_canciones;

IF OBJECT_ID('dbo.playlists', 'U') IS NOT NULL
    DROP TABLE dbo.playlists;

SELECT name 
FROM sys.tables;