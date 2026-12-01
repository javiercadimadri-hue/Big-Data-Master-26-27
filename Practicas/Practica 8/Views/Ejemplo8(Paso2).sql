ALTER TABLE dbo.demo_artistas ADD sello nvarchar(50) NULL;
GO

UPDATE dbo.demo_artistas SET sello = N'Sello Norte' WHERE artista_id = 1;

SELECT * FROM dbo.vw_demo_artistas WHERE artista_id <= 2;