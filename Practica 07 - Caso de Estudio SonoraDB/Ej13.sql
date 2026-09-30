SELECT 
    nombre_usuario, 
    fecha_alta, 
    DATEDIFF(day, fecha_alta, '2026-09-24') AS dias_antiguedad
FROM dbo.usuarios
ORDER BY dias_antiguedad DESC;