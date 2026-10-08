SELECT gp.genero_principal,
       COUNT(*) AS reproducciones_validas,
       CAST(SUM(v.segundos_escuchados) / 60.0 AS decimal(6,1)) AS minutos
FROM dbo.vw_reproducciones_validas AS v
JOIN dbo.canciones           AS c  ON c.cancion_id = v.cancion_id
JOIN dbo.vw_genero_principal AS gp ON gp.genero_id = c.genero_id
GROUP BY gp.genero_principal
ORDER BY reproducciones_validas DESC;