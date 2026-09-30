-- 1. Canciones para la playlist 1
INSERT INTO dbo.playlist_canciones (playlist_id, cancion_id)
VALUES 
    (1, 103),
    (1, 104),
    (1, 113);

-- 2. Canciones para la playlist 2
INSERT INTO dbo.playlist_canciones (playlist_id, cancion_id)
VALUES 
    (2, 106),
    (2, 107),
    (2, 110);

-- 3. Canciones para la playlist 3 (House y Techno mediante JOIN)
INSERT INTO dbo.playlist_canciones (playlist_id, cancion_id)
SELECT 3, c.cancion_id
FROM dbo.canciones c
INNER JOIN dbo.generos g ON c.genero_id = g.genero_id
WHERE g.nombre IN ('House', 'Techno');