CREATE OR ALTER VIEW dbo.vw_reproducciones_detalle
AS
SELECT v.reproduccion_id,
       v.fecha_hora,
       u.usuario_id,
       u.nombre_usuario,
       u.pais            AS pais_usuario,
       u.plan_suscripcion,
       c.titulo,
       a.nombre          AS artista,
       g.nombre          AS genero,
       v.dispositivo,
       v.segundos_escuchados
FROM dbo.vw_reproducciones_validas AS v
JOIN dbo.usuarios  AS u ON u.usuario_id = v.usuario_id
JOIN dbo.canciones AS c ON c.cancion_id = v.cancion_id
JOIN dbo.artistas  AS a ON a.artista_id = c.artista_id
JOIN dbo.generos   AS g ON g.genero_id  = c.genero_id;
GO