CREATE OR ALTER VIEW dbo.vw_usuarios_latam AS
SELECT 
    usuario_id,
    nombre_usuario,
    pais,
    plan_suscripcion,
    fecha_alta
FROM dbo.usuarios
WHERE pais IN ('MX', 'AR', 'CO', 'CL', 'PE', 'UY', 'EC', 'VE', 'BO', 'PY') 
GO