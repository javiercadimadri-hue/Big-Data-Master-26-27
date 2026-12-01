-- 1. Iniciamos la transacción
BEGIN TRANSACTION;

-- 2. Insertamos la nueva reproducción
INSERT INTO dbo.reproducciones (reproduccion_id, usuario_id, cancion_id, fecha_hora, segundos_escuchados, dispositivo, tipo_contenido)
VALUES (44, 6, 102, '2026-09-22 21:00', 201, 'Smart TV', 'Canción');

-- 3. Consultamos la fila específica en la vista usando NOEXPAND
SELECT 
    dispositivo,
    conteo_reproducciones AS reproducciones,
    CAST(suma_segundos / 60.0 AS decimal(8,1)) AS minutos,
    CAST(suma_segundos * 1.0 / conteo_reproducciones AS decimal(8,1)) AS media_segundos
FROM dbo.vw_ix_consumo_dispositivo WITH (NOEXPAND)
WHERE dispositivo = 'Smart TV';

-- 4. Deshacemos el cambio para no alterar permanentemente la base de datos
ROLLBACK TRANSACTION;