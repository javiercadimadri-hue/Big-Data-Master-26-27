CREATE OR ALTER VIEW dbo.vw_saltos 
AS 
SELECT r.reproduccion_id,u.nombre_usuario ,c.titulo,r.fecha_hora,r.segundos_escuchados
FROM reproducciones as r
INNER JOIN usuarios as u
ON u.usuario_id=r.usuario_id
INNER JOIN canciones as c
ON r.cancion_id =c.cancion_id
WHERE r.tipo_contenido='Canción' AND r.segundos_escuchados < 30
GO

SELECT nombre_usuario ,titulo,segundos_escuchados,fecha_hora
FROM dbo.vw_saltos 