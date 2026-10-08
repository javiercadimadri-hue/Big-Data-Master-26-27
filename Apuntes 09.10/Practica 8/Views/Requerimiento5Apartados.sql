BEGIN TRANSACTION;


UPDATE dbo.vw_usuarios_latam 
SET plan_suscripcion = 'Premium' 
WHERE nombre_usuario = 'nachox';


UPDATE dbo.vw_usuarios_latam 
SET pais = 'ES' 
WHERE nombre_usuario = 'juanpi';


UPDATE dbo.vw_usuarios_latam 
SET plan_suscripcion = 'Premium' 
WHERE nombre_usuario = 'marta_rock';

ROLLBACK TRANSACTION;