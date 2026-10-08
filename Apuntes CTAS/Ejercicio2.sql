DROP TABLE IF EXISTS #usuarios_pago
GO

CREATE TABLE #usuarios_pago (
    usuario_id        int PRIMARY KEY,
    nombre            VARCHAR(50),
    plan_suscripcion  VARCHAR(20),
    pais              VARCHAR(20)
);
GO

INSERT INTO #usuarios_pago (usuario_id, nombre, plan_suscripcion, pais)
SELECT
    u.usuario_id,
    u.nombre_usuario,
    u.plan_suscripcion,
    u.pais
FROM dbo.usuarios AS u
WHERE u.plan_suscripcion IN ('Premium','Familiar');
GO

SELECT pais, COUNT(*)
FROM #usuarios_pago
GROUP BY pais;