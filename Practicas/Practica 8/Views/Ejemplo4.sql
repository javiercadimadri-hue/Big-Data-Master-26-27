SELECT TOP (3) titulo, artista, reproducciones_validas, oyentes, minutos
FROM dbo.vw_kpi_cancion
ORDER BY minutos DESC;