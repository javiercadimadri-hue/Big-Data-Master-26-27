SELECT 
    pais,
    plan_suscripcion,
    reproducciones_validas,
    minutos
FROM dbo.vw_bi_consumo_pais_plan
ORDER BY minutos DESC;