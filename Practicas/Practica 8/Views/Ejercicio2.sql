CREATE OR ALTER VIEW dbo.vw_usuarios_pago 
AS
SELECT usuario_id,nombre_usuario,pais,plan_suscripcion,fecha_alta,email
FROM dbo.usuarios
WHERE plan_suscripcion IN ('Premium','Familiar')
GO
SELECT usuario_id,nombre_usuario,pais,plan_suscripcion,fecha_alta
FROM dbo.vw_usuarios_pago
ORDER BY fecha_alta ASC