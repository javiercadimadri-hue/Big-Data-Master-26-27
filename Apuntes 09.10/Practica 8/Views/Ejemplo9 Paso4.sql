BEGIN TRAN;

UPDATE dbo.vw_usuarios_free
SET pais = 'AR'
WHERE nombre_usuario = N'nachox';

ROLLBACK;