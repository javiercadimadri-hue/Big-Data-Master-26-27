SELECT titulo 
FROM dbo.canciones as c INNER JOIN dbo.reproducciones as r
ON c.cancion_id = r.cancion_id
WHERE r.dispositivo IN (SELECT dispositivo FROM dbo.reproducciones WHERE dispositivo='Smart TV' )
ORDER BY titulo