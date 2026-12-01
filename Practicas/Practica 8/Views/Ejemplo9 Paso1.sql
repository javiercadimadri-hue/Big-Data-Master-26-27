CREATE OR ALTER VIEW dbo.vw_usuarios_free
AS
SELECT usuario_id, nombre_usuario, pais, plan_suscripcion, fecha_alta
FROM dbo.usuarios
WHERE plan_suscripcion = N'Free';
GO

SELECT usuario_id, nombre_usuario, pais, plan_suscripcion
FROM dbo.vw_usuarios_free
ORDER BY usuario_id;