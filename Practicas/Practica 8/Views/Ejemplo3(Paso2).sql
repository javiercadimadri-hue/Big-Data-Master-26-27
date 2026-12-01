SELECT titulo, artista, fecha_lanzamiento
FROM dbo.vw_kpi_cancion
WHERE reproducciones_validas = 0
ORDER BY titulo;