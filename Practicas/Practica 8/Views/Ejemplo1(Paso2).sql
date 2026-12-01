SELECT (SELECT COUNT(*) FROM dbo.reproducciones)            AS total_reproducciones,
       (SELECT COUNT(*) FROM dbo.vw_reproducciones_validas) AS reproducciones_validas;