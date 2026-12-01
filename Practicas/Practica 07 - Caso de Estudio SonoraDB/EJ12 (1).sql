SELECT 
    nombre, 
    nombre || ' (' || pais || ')' AS etiqueta,
    LEN(nombre) AS longitud
FROM dbo.artistas
ORDER BY nombre ASC;