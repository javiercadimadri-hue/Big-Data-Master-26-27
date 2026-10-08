WITH limpieza AS (
   
    SELECT usuario_id, segundos_escuchados
    FROM dbo.reproducciones
    WHERE segundos_escuchados >= 30
),
enriquecer AS (
   
    SELECT l.usuario_id, l.segundos_escuchados, u.pais, u.plan_suscripcion
    FROM limpieza AS l
    INNER JOIN dbo.usuarios AS u 
        ON l.usuario_id = u.usuario_id
),
agregar AS(
SELECT
    pais,plan_suscripcion,COUNT(*) as reproducciones,CAST(SUM(segundos_escuchados) / 60.0 AS decimal(6,1)) AS minutos
    FROM enriquecer
    GROUP BY pais,plan_suscripcion
)
SELECT *
FROM agregar
ORDER BY minutos DESC;