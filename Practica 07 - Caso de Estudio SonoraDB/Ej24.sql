SELECT u.nombre_usuario, u.plan_suscripcion, u.fecha_alta
FROM dbo.usuarios u
LEFT JOIN dbo.reproducciones r ON u.usuario_id = r.usuario_id
WHERE r.reproduccion_id IS NULL;