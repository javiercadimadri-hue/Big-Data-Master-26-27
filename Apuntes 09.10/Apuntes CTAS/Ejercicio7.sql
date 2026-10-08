DROP TABLE IF EXISTS #catalogo;

-- 1. Copiar los datos en la tabla temporal
SELECT cancion_id, titulo, duracion_seg
INTO #catalogo
FROM dbo.canciones;

-- 2. Añadir la columna formato
ALTER TABLE #catalogo ADD formato NVARCHAR(20);

-- 3. Rellenar la columna
UPDATE #catalogo
SET formato = CASE 
    WHEN duracion_seg < 180 THEN 'Corta'
    WHEN duracion_seg BETWEEN 180 AND 300 THEN 'Estándar'
    ELSE 'Larga'
END;

-- 4. Mostrar recuento por formato
SELECT formato, COUNT(*) AS canciones
FROM #catalogo
GROUP BY formato
ORDER BY canciones DESC, formato ASC;

-- 5. Borrar las cortas
DELETE FROM #catalogo WHERE formato = 'Corta';

-- 6. Comprobar recuentos finales
SELECT 
    (SELECT COUNT(*) FROM #catalogo) AS filas_catalogo_temporal,
    (SELECT COUNT(*) FROM dbo.canciones) AS filas_canciones;