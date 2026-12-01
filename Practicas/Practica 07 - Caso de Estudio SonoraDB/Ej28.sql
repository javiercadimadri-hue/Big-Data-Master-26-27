SELECT pais FROM dbo.artistas
UNION
SELECT pais FROM dbo.usuarios
ORDER BY pais;
SELECT pais FROM dbo.artistas
UNION ALL
SELECT pais FROM dbo.usuarios;