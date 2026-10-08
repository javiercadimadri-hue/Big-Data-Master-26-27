BEGIN TRAN;

UPDATE dbo.vw_usuarios_free
SET plan_suscripcion = N'Premium'
WHERE nombre_usuario = N'nachox';

SELECT COUNT(*) AS usuarios_free FROM dbo.vw_usuarios_free;

SELECT nombre_usuario, plan_suscripcion
FROM dbo.usuarios
WHERE nombre_usuario = N'nachox';

ROLLBACK;