BEGIN TRAN;

INSERT INTO dbo.reproducciones
    (reproduccion_id, usuario_id, cancion_id, fecha_hora, segundos_escuchados, dispositivo, tipo_contenido)
VALUES (44, 8, 115, '2026-09-22 12:00', 330, N'Móvil', N'Canción');

SELECT cancion_id, reproducciones_validas, segundos
FROM dbo.vw_ix_consumo_cancion WITH (NOEXPAND)
WHERE cancion_id = 115;

ROLLBACK;