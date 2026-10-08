SELECT TOP (5) c.titulo,
       v.reproducciones_validas,
       CAST(v.segundos / 60.0 AS decimal(6,1)) AS minutos
FROM dbo.vw_ix_consumo_cancion AS v WITH (NOEXPAND)
JOIN dbo.canciones AS c ON c.cancion_id = v.cancion_id
ORDER BY v.reproducciones_validas DESC, v.segundos DESC;