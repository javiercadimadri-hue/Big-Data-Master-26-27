CREATE OR ALTER VIEW dbo.vw_usuarios_directorio
AS
SELECT usuario_id, nombre_usuario, pais, plan_suscripcion, fecha_alta
FROM dbo.usuarios;
GO

SELECT usuario_id, nombre_usuario, plan_suscripcion, fecha_alta
FROM dbo.vw_usuarios_directorio
WHERE pais = 'ES'
ORDER BY fecha_alta;