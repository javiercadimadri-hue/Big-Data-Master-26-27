EXEC sp_refreshview N'dbo.vw_demo_artistas';

SELECT * FROM dbo.vw_demo_artistas WHERE artista_id <= 2;