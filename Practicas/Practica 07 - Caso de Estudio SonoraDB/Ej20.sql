SELECT 
    u.plan_suscripcion,
    r.tipo_contenido,
    COUNT(r.reproduccion_id) AS reproducciones
FROM dbo.usuarios AS u
INNER JOIN reproducciones AS r ON u.usuario_id = r.usuario_id
GROUP BY u.plan_suscripcion, r.tipo_contenido
ORDER BY u.plan_suscripcion, r.tipo_contenido;