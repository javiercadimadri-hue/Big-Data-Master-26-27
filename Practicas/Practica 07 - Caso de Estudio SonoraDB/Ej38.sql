
BEGIN TRANSACTION;


UPDATE dbo.usuarios
SET plan_suscripcion = 'Premium'
WHERE usuario_id = 2;


SELECT plan_suscripcion 
FROM dbo.usuarios 
WHERE usuario_id = 2;


ROLLBACK;

SELECT plan_suscripcion 
FROM dbo.usuarios 
WHERE usuario_id = 2;