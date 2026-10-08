DROP VIEW IF EXISTS dbo.vw_demo_artistas;
DROP TABLE IF EXISTS dbo.demo_artistas;

CREATE TABLE dbo.demo_artistas (
    artista_id  int            NOT NULL,
    nombre      nvarchar(100)  NOT NULL,
    pais        char(2)        NOT NULL
);

INSERT INTO dbo.demo_artistas (artista_id, nombre, pais)
SELECT artista_id, nombre, pais
FROM dbo.artistas;
GO

CREATE OR ALTER VIEW dbo.vw_demo_artistas
AS
SELECT * FROM dbo.demo_artistas;
GO

SELECT * FROM dbo.vw_demo_artistas WHERE artista_id <= 2;