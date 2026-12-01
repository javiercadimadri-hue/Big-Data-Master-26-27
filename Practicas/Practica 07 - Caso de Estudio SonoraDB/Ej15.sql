SELECT
COUNT(cancion_id),MIN(duracion_seg) AS duracion_min,MAX(duracion_seg) AS duracion_max,AVG(ROUND(duracion_seg,2)) AS media_entera, AVG(duracion_seg) AS media_decimal
FROM dbo.canciones 