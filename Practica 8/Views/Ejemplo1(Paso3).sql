SELECT reproduccion_id, cancion_id, fecha_hora, segundos_escuchados, dispositivo
FROM dbo.vw_reproducciones_validas
WHERE usuario_id = 4
ORDER BY fecha_hora;