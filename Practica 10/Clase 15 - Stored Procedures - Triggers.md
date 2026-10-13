**Ejercicios de refuerzo -- Stored Procedures**

Ejercicio 1:

![](media/media/image.png){width="6.260416666666667in"
height="5.479166666666667in"}

Ejercicio 2:

![](media/media/image2.png){width="3.9270833333333335in"
height="6.260416666666667in"}

Ejercicio 3:

RESPUESTA (Análisis previo):

a\) EXEC dbo.usp_top_canciones \'2026-09-16\'; -\> Falla (Msg 201:
Procedimiento o función espera el parámetro \'@hasta\', que no se ha
proporcionado).

b\) EXEC dbo.usp_top_canciones \@plan = N\'Familiar\', \@hasta =
\'2026-09-23\', \@desde = \'2026-09-16\'; -\> Funciona correctamente y
devuelve resultados.

c\) EXEC dbo.usp_top_canciones \'2026-09-16\', \'2026-09-23\',
N\'Free\'; -\> Funciona correctamente (asigna parámetros posicionales y
usa el opcional).

d\) EXEC dbo.usp_top_canciones \@desde = \'2026-09-16\', \'2026-09-23\';
-\> Falla (Msg 8163: El parámetro \'@hasta\' se ha suministrado más de
una vez, ya que se dio por posición primero y luego se omitió mal o hubo
conflicto con los valores predeterminados/posicionales).

e\) EXEC dbo.usp_top_canciones \'2026-09-23\', \'2026-09-16\'; -\> No da
error de ejecución SQL, pero devuelve 0 filas porque la fecha de inicio
es posterior a la final.

Comprobación ejecutándolas de una en una:

a\) EXEC dbo.usp_top_canciones \'2026-09-16\';

b\) EXEC dbo.usp_top_canciones \@plan = N\'Familiar\', \@hasta =
\'2026-09-23\', \@desde = \'2026-09-16\';

c\) EXEC dbo.usp_top_canciones \'2026-09-16\', \'2026-09-23\',
N\'Free\';

d\) EXEC dbo.usp_top_canciones \@desde = \'2026-09-16\', \'2026-09-23\';

e\) EXEC dbo.usp_top_canciones \'2026-09-23\', \'2026-09-16\';

Ejercicio 4:

![](media/media/image3.png){width="4.03125in"
height="6.260416666666667in"}

Ejercicio 5:

![](media/media/image4.png){width="3.5520833333333335in"
height="6.260416666666667in"}

Ejercicio 6:

CREATE OR ALTER PROCEDURE dbo.usp_segmento_usuario\
\@nombre_usuario nvarchar(50),\
\@desde date,\
\@hasta date\
AS\
BEGIN\
SET NOCOUNT ON;\
\
IF NOT EXISTS (SELECT 1 FROM dbo.usuarios WHERE nombre_usuario =
\@nombre_usuario)\
BEGIN\
PRINT N\'Usuario no encontrado: \' + \@nombre_usuario;\
RETURN 1;\
END\
\
DECLARE \@minutos decimal(10,1);\
\
SELECT \@minutos = CAST(ISNULL(SUM(r.segundos_escuchados), 0) / 60.0 AS
decimal(10,1))\
FROM dbo.usuarios u\
JOIN dbo.reproducciones r ON u.usuario_id = r.usuario_id\
WHERE u.nombre_usuario = \@nombre_usuario\
AND r.tipo_contenido = N\'Canción\'\
AND r.segundos_escuchados \>= 30\
AND r.fecha_hora \>= \@desde AND r.fecha_hora \< \@hasta;\
\
DECLARE \@segmento nvarchar(20);\
SET \@segmento = CASE\
WHEN \@minutos \>= 10.0 THEN N\'Intensivo\'\
WHEN \@minutos \>= 6.0 THEN N\'Habitual\'\
WHEN \@minutos \> 0.0 THEN N\'Ocasional\'\
ELSE N\'Sin actividad\'\
END;\
\
SELECT \@nombre_usuario AS nombre, \@minutos AS minutos, \@segmento AS
segmento;\
RETURN 0;\
END;\
GO\
\
DECLARE \@rc int;\
EXEC \@rc = dbo.usp_segmento_usuario \@nombre_usuario = N\'lucia.m\',
\@desde = \'2026-09-16\', \@hasta = \'2026-09-23\';\
PRINT \'Código de retorno: \' + CAST(@rc AS nvarchar);\
\
EXEC \@rc = dbo.usp_segmento_usuario \@nombre_usuario = N\'marta_rock\',
\@desde = \'2026-09-16\', \@hasta = \'2026-09-23\';\
EXEC \@rc = dbo.usp_segmento_usuario \@nombre_usuario = N\'sofi.trap\',
\@desde = \'2026-09-16\', \@hasta = \'2026-09-23\';\
EXEC \@rc = dbo.usp_segmento_usuario \@nombre_usuario = N\'vale_indie\',
\@desde = \'2026-09-16\', \@hasta = \'2026-09-23\';\
EXEC \@rc = dbo.usp_segmento_usuario \@nombre_usuario = N\'fantasma\',
\@desde = \'2026-09-16\', \@hasta = \'2026-09-23\';

![](media/media/image5.png){width="4.917352362204724in"
height="4.261011592300962in"}

Ejercicio 7:

![](media/media/image6.png){width="4.927771216097987in"
height="4.198502843394576in"}

Ejercicio 8:

![](media/media/image7.png){width="6.260416666666667in"
height="5.28125in"}

Ejercicio 9:

![](media/media/image8.png){width="5.073624234470691in"
height="6.146691819772529in"}

Ejercicio 10;

\-- Recreación de tablas y script inicial indicado en el enunciado\
DROP TABLE IF EXISTS dbo.bajas_usuarios;\
\
CREATE TABLE dbo.bajas_usuarios (\
usuario_id int NOT NULL PRIMARY KEY,\
nombre_usuario nvarchar(50) NOT NULL,\
motivo nvarchar(30) NOT NULL,\
fecha_baja datetime2(0) NOT NULL DEFAULT SYSDATETIME(),\
CONSTRAINT CK_bajas_usuarios_motivo\
CHECK (motivo IN (N\'Solicitud del usuario\', N\'Impago\',
N\'Fraude\'))\
);\
GO\
\
\-- c) y d) Versión robusta con plantilla y control de errores\
CREATE OR ALTER PROCEDURE dbo.usp_baja_usuario\
\@nombre_usuario nvarchar(50),\
\@motivo nvarchar(30)\
AS\
BEGIN\
SET NOCOUNT ON;\
\
IF NOT EXISTS (SELECT 1 FROM dbo.usuarios WHERE nombre_usuario =
\@nombre_usuario)\
BEGIN\
RAISERROR(N\'El usuario no existe.\', 16, 1);\
RETURN;\
END\
\
DECLARE \@usuario_id int;\
SELECT \@usuario_id = usuario_id FROM dbo.usuarios WHERE nombre_usuario
= \@nombre_usuario;\
\
BEGIN TRY\
BEGIN TRAN;\
\
DELETE FROM dbo.reproducciones\
WHERE usuario_id = \@usuario_id;\
\
INSERT INTO dbo.bajas_usuarios (usuario_id, nombre_usuario, motivo)\
VALUES (@usuario_id, \@nombre_usuario, \@motivo);\
\
DELETE FROM dbo.usuarios\
WHERE usuario_id = \@usuario_id;\
\
COMMIT TRAN;\
END TRY\
BEGIN CATCH\
IF @@TRANCOUNT \> 0\
ROLLBACK TRAN;\
\
DECLARE \@ErrorMessage nvarchar(4000) = ERROR_MESSAGE();\
RAISERROR(@ErrorMessage, 16, 1);\
END CATCH;\
END;\
GO\
![](media/media/image9.png){width="4.927771216097987in"
height="5.927911198600175in"}

Ejercicio 11:

CREATE OR ALTER PROCEDURE dbo.usp_refrescar_resumen_diario\
\@desde date,\
\@hasta date\
AS\
BEGIN\
SET NOCOUNT ON;\
\
DECLARE \@inicio datetime2(0) = SYSDATETIME();\
DECLARE \@proceso nvarchar(100) = N\'usp_refrescar_resumen_diario\';\
DECLARE \@filas_insertadas int = NULL;\
\
IF \@desde \>= \@hasta\
BEGIN\
INSERT INTO dbo.log_cargas (proceso, inicio, fin, estado,
mensaje_error)\
VALUES (@proceso, \@inicio, SYSDATETIME(), N\'Error\', N\'Periodo no
válido: \@desde debe ser anterior a \@hasta.\');\
\
RAISERROR(N\'Periodo no válido: \@desde debe ser anterior a \@hasta.\',
16, 1);\
RETURN;\
END\
\
BEGIN TRY\
BEGIN TRAN;\
\
DELETE FROM dbo.resumen_diario\
WHERE dia \>= \@desde AND dia \< \@hasta;\
\
INSERT INTO dbo.resumen_diario (dia, reproducciones, oyentes, minutos)\
SELECT CAST(fecha_hora AS date), COUNT(\*), COUNT(DISTINCT usuario_id),\
CAST(SUM(segundos_escuchados) / 60.0 AS decimal(8,1))\
FROM dbo.reproducciones\
WHERE tipo_contenido = N\'Canción\' AND segundos_escuchados \>= 30\
AND fecha_hora \>= \@desde AND fecha_hora \< \@hasta\
GROUP BY CAST(fecha_hora AS date);\
\
SET \@filas_insertadas = @@ROWCOUNT;\
\
COMMIT TRAN;\
\
INSERT INTO dbo.log_cargas (proceso, inicio, fin, filas_insertadas,
estado)\
VALUES (@proceso, \@inicio, SYSDATETIME(), \@filas_insertadas,
N\'OK\');\
\
END TRY\
BEGIN CATCH\
IF @@TRANCOUNT \> 0\
ROLLBACK TRAN;\
\
DECLARE \@err nvarchar(4000) = ERROR_MESSAGE();\
\
INSERT INTO dbo.log_cargas (proceso, inicio, fin, estado,
mensaje_error)\
VALUES (@proceso, \@inicio, SYSDATETIME(), N\'Error\', \@err);\
\
RAISERROR(@err, 16, 1);\
END CATCH;\
END;\
GO\
\
\-- Pruebas\
EXEC dbo.usp_refrescar_resumen_diario \@desde = \'2026-09-16\', \@hasta
= \'2026-09-23\';\
EXEC dbo.usp_refrescar_resumen_diario \@desde = \'2026-09-23\', \@hasta
= \'2026-09-16\';\
\
\-- Consultar últimas filas del log\
SELECT TOP 2 proceso, filas_insertadas, estado, mensaje_error\
FROM dbo.log_cargas\
ORDER BY log_id DESC;\
\
Ejercicio 12:

Clasificación de los fragmentos:

\- A: NO es idempotente. Si se ejecuta dos veces, intentará insertar las
mismas filas de resumen diario duplicando claves o valores sumados
incorrectamente si no hay clave única/primary key.

Arreglo: Usar un enfoque de borrado previo (como en el procedimiento
anterior) o un MERGE / UPSERT.

\- B: NO es idempotente. Sumar 5 segundos a la duración cada vez que se
ejecute alterará de forma acumulativa e incorrecta el catálogo.

Arreglo: Sustituir el UPDATE acumulativo por una actualización basada en
un campo de control o establecer un valor fijo/condicional verificado.

\- C: Sí es idempotente. Asignar un valor estático (\`pais = \'PR\'\`)
deja la tabla exactamente en el mismo estado sin importar cuántas veces
se ejecute.

\- D: Sí es idempotente. Borrar registros anteriores a una fecha fija
elimina los datos que cumplen la condición; una segunda ejecución ya no
encontrará registros que borrar.

\- E: NO es idempotente (y NO debe arreglarse). Registrar cada inicio de
ejecución en un log de auditoría debe añadir una fila nueva por cada
llamada por diseño.

**Ejercicio 13:**

CREATE OR ALTER PROCEDURE dbo.usp_cargar_usuarios

AS

BEGIN

SET NOCOUNT ON;

DECLARE \@inicio datetime2(0) = SYSDATETIME();

DECLARE \@proceso nvarchar(100) = N\'usp_cargar_usuarios\';

DECLARE \@filas_leidas int = 0;

DECLARE \@filas_insertadas int = 0;

DECLARE \@filas_rechazadas int = 0;

\-- 1. Anotar inicio en el log

INSERT INTO dbo.log_cargas (proceso, inicio, estado)

VALUES (@proceso, \@inicio, N\'En curso\');

DECLARE \@log_id int = SCOPE_IDENTITY();

BEGIN TRY

\-- 2. Preparar tabla temporal con reglas de validación y limpieza

DROP TABLE IF EXISTS #tmp_lote;

SELECT DISTINCT

usuario_id,

nombre_usuario,

email,

pais,

CASE WHEN plan_suscripcion = N\'Family\' THEN N\'Familiar\' ELSE
plan_suscripcion END AS plan_suscripcion,

fecha_alta,

CAST(NULL AS nvarchar(60)) AS motivo

INTO #tmp_lote

FROM dbo.stg_usuarios_2309;

SELECT \@filas_leidas = COUNT(\*) FROM #tmp_lote;

\-- Descartar usuarios que ya existen en la tabla definitiva

DELETE t

FROM #tmp_lote t

JOIN dbo.usuarios u ON t.usuario_id = u.usuario_id;

\-- Marcar motivos de rechazo

UPDATE #tmp_lote

SET motivo = N\'Email vacío\'

WHERE email IS NULL OR LTRIM(RTRIM(email)) = N\'\';

UPDATE #tmp_lote

SET motivo = N\'Plan no reconocido\'

WHERE motivo IS NULL

AND plan_suscripcion NOT IN (N\'Free\', N\'Premium\', N\'Familiar\');

\-- 3. Transacción para guardar rechazos e insertar correctos

BEGIN TRAN;

INSERT INTO dbo.rechazos_altas (log_id, usuario_id, nombre_usuario,
motivo)

SELECT \@log_id, usuario_id, nombre_usuario, motivo

FROM #tmp_lote

WHERE motivo IS NOT NULL;

SET \@filas_rechazadas = @@ROWCOUNT;

INSERT INTO dbo.usuarios (usuario_id, nombre_usuario, email, pais,
plan_suscripcion, fecha_alta)

SELECT usuario_id, nombre_usuario, email, pais, plan_suscripcion,
fecha_alta

FROM #tmp_lote

WHERE motivo IS NULL;

SET \@filas_insertadas = @@ROWCOUNT;

COMMIT TRAN;

\-- 4. Anotar fin exitoso en el log

UPDATE dbo.log_cargas

SET fin = SYSDATETIME(),

filas_leidas = \@filas_leidas,

filas_insertadas = \@filas_insertadas,

filas_rechazadas = \@filas_rechazadas,

estado = N\'OK\'

WHERE log_id = \@log_id;

END TRY

BEGIN CATCH

IF @@TRANCOUNT \> 0

ROLLBACK TRAN;

DECLARE \@err nvarchar(4000) = ERROR_MESSAGE();

UPDATE dbo.log_cargas

SET fin = SYSDATETIME(),

filas_leidas = \@filas_leidas,

filas_insertadas = \@filas_insertadas,

filas_rechazadas = \@filas_rechazadas,

estado = N\'Error\',

mensaje_error = \@err

WHERE log_id = \@log_id;

RAISERROR(@err, 16, 1);

END CATCH;

END;

GO

\-- Ejecutar dos veces

EXEC dbo.usp_cargar_usuarios;

EXEC dbo.usp_cargar_usuarios;

\-- Consultas de comprobación solicitadas

SELECT TOP 2 proceso, filas_leidas, filas_insertadas, filas_rechazadas,
estado

FROM dbo.log_cargas

ORDER BY log_id DESC;

SELECT usuario_id, nombre_usuario, motivo

FROM dbo.rechazos_altas;

SELECT COUNT(\*) AS total_usuarios FROM dbo.usuarios;

\-- Limpieza final requerida (borrar usuarios con id \> 10)

DELETE FROM dbo.usuarios WHERE usuario_id \> 10;

#  **Ejercicios de refuerzo-Triggers**

**Ejercicio 1:**

![](media/media/imagea.png){width="5.115297462817148in"
height="6.115436351706037in"}

Ejercicio 2:

![](media/media/imageb.png){width="5.3125in"
height="6.260416666666667in"}

Ejercicio 3.

![](media/media/imagec.png){width="5.146551837270342in"
height="5.532022090988627in"}

Ejercicio 4:

DROP TABLE IF EXISTS dbo.historial_puestos;\
\
CREATE TABLE dbo.historial_puestos (\
cambio_id int IDENTITY(1,1) NOT NULL PRIMARY KEY,\
empleado_id int NOT NULL,\
puesto_anterior nvarchar(50) NOT NULL,\
puesto_nuevo nvarchar(50) NOT NULL,\
fecha_cambio datetime2(0) NOT NULL DEFAULT SYSDATETIME()\
);\
GO\
\
CREATE OR ALTER TRIGGER dbo.trg_empleados_historial_puestos\
ON dbo.empleados\
AFTER UPDATE\
AS\
BEGIN\
SET NOCOUNT ON;\
\
INSERT INTO dbo.historial_puestos (empleado_id, puesto_anterior,
puesto_nuevo)\
SELECT i.empleado_id, d.puesto, i.puesto\
FROM inserted i\
JOIN deleted d ON i.empleado_id = d.empleado_id\
WHERE i.puesto \<\> d.puesto;\
END;\
GO\
\
\-- Pruebas indicadas\
UPDATE dbo.empleados SET puesto = N\'Senior Data Engineer\' WHERE puesto
= N\'Data Engineer\';\
UPDATE dbo.empleados SET jefe_id = 2 WHERE nombre = N\'Carmen Lozano\';\
UPDATE dbo.empleados SET puesto = puesto;\
\
\-- Consultar historial\
SELECT empleado_id, puesto_anterior, puesto_nuevo\
FROM dbo.historial_puestos\
ORDER BY empleado_id;\
\
\-- Limpieza y restauración del punto de partida\
DROP TRIGGER IF EXISTS dbo.trg_empleados_historial_puestos;\
\
UPDATE dbo.empleados SET puesto = N\'Data Engineer\' WHERE empleado_id
IN (5, 6);\
UPDATE dbo.empleados SET jefe_id = 4 WHERE empleado_id = 7;\
DROP TABLE IF EXISTS dbo.historial_puestos;

![](media/media/imaged.png){width="4.865262467191601in"
height="0.9584667541557306in"}

Ejercicio 5:

![](media/media/imagee.png){width="4.990279965004374in"
height="1.718989501312336in"}

DROP TABLE IF EXISTS dbo.contador_canciones\
\
SELECT c.cancion_id,\
(SELECT COUNT(\*) FROM dbo.reproducciones AS r WHERE r.cancion_id =
c.cancion_id) AS total\
INTO dbo.contador_canciones\
FROM dbo.canciones AS c;\
GO\
\
CREATE OR ALTER TRIGGER dbo.trg_reproducciones_contador\
ON dbo.reproducciones\
AFTER INSERT\
AS\
BEGIN\
SET NOCOUNT ON;\
\
UPDATE dbo.contador_canciones\
SET total = total + 1\
WHERE cancion_id = (SELECT cancion_id FROM inserted);\
END;\
GO\
\
\-- a) Inserta la reproducción individual\
INSERT INTO dbo.reproducciones\
(reproduccion_id, usuario_id, cancion_id, fecha_hora,
segundos_escuchados, dispositivo, tipo_contenido)\
VALUES (44, 1, 103, \'2026-09-23 08:00\', 176, N\'Móvil\',
N\'Canción\');\
\
SELECT total FROM dbo.contador_canciones WHERE cancion_id = 103;\
\
\-- b) Lote múltiple (falla o actualiza mal porque el trigger original
asume una sola fila con subconsulta escalar)\
INSERT INTO dbo.reproducciones\
(reproduccion_id, usuario_id, cancion_id, fecha_hora,
segundos_escuchados, dispositivo, tipo_contenido) VALUES\
(45, 4, 103, \'2026-09-23 09:00\', 176, N\'Móvil\', N\'Canción\'),\
(46, 6, 103, \'2026-09-23 09:30\', 176, N\'Smart TV\', N\'Canción\'),\
(47, 3, 108, \'2026-09-23 10:00\', 167, N\'Escritorio\', N\'Canción\'),\
(48, 5, NULL, \'2026-09-23 10:05\', 30, N\'Móvil\', N\'Anuncio\');\
\
\-- c) Reescribir el trigger para soportar conjuntos (multifila) usando
JOIN con inserted\
CREATE OR ALTER TRIGGER dbo.trg_reproducciones_contador\
ON dbo.reproducciones\
AFTER INSERT\
AS\
BEGIN\
SET NOCOUNT ON;\
\
UPDATE cc\
SET cc.total = cc.total + sub.cant\
FROM dbo.contador_canciones cc\
JOIN (\
SELECT cancion_id, COUNT(\*) AS cant\
FROM inserted\
WHERE cancion_id IS NOT NULL\
GROUP BY cancion_id\
) sub ON cc.cancion_id = sub.cancion_id;\
END;\
GO\
\
\-- d) Borrar reproducciones de prueba (\> 43) y comprobar
discrepancias\
DELETE FROM dbo.reproducciones WHERE reproduccion_id \> 43;\
\
\-- Explicación: Mantener totales derivados mediante triggers es frágil.
Si se borran registros de forma masiva o se manipulan datos sin pasar
por los eventos de inserción contemplados, el contador se desincroniza
de la realidad de la tabla base.\
\
\-- Limpieza\
DROP TRIGGER IF EXISTS dbo.trg_reproducciones_contador;\
DROP TABLE IF EXISTS dbo.contador_canciones;

Ejercicio 6:

DROP TABLE IF EXISTS dbo.aud_artistas;\
\
CREATE TABLE dbo.aud_artistas (\
auditoria_id int IDENTITY(1,1) NOT NULL PRIMARY KEY,\
operacion char(1) NOT NULL CHECK (operacion IN (\'I\', \'U\', \'D\')),\
artista_id int NOT NULL,\
nombre nvarchar(100) NOT NULL,\
fecha datetime2(0) NOT NULL DEFAULT SYSDATETIME(),\
usuario_bd nvarchar(128) NOT NULL DEFAULT USER_NAME()\
);\
GO\
\
CREATE OR ALTER TRIGGER dbo.trg_artistas_auditoria\
ON dbo.artistas\
AFTER INSERT, UPDATE, DELETE\
AS\
BEGIN\
SET NOCOUNT ON;\
\
\-- Inserciones (I)\
IF EXISTS (SELECT 1 FROM inserted) AND NOT EXISTS (SELECT 1 FROM
deleted)\
BEGIN\
INSERT INTO dbo.aud_artistas (operacion, artista_id, nombre)\
SELECT \'I\', artista_id, nombre FROM inserted;\
END\
\
\-- Borrados (D)\
ELSE IF EXISTS (SELECT 1 FROM deleted) AND NOT EXISTS (SELECT 1 FROM
inserted)\
BEGIN\
INSERT INTO dbo.aud_artistas (operacion, artista_id, nombre)\
SELECT \'D\', artista_id, nombre FROM deleted;\
END\
\
\-- Actualizaciones (U)\
ELSE IF EXISTS (SELECT 1 FROM inserted) AND EXISTS (SELECT 1 FROM
deleted)\
BEGIN\
INSERT INTO dbo.aud_artistas (operacion, artista_id, nombre)\
SELECT \'U\', i.artista_id, i.nombre\
FROM inserted i;\
END\
END;\
GO\
\
\-- Pruebas solicitadas\
INSERT INTO dbo.artistas (artista_id, nombre, pais, genero_id) VALUES\
(10, N\'Aurora Boreal\', \'ES\', 11),\
(11, N\'Trío Magnético\', \'MX\', 9);\
\
UPDATE dbo.artistas SET nombre = N\'Aurora Boreal & Cía\' WHERE
artista_id = 10;\
UPDATE dbo.artistas SET pais = \'PT\' WHERE artista_id = 999;\
DELETE FROM dbo.artistas WHERE artista_id IN (10, 11);\
\
\-- Consulta de la auditoría\
SELECT operacion, artista_id, nombre\
FROM dbo.aud_artistas\
ORDER BY operacion, artista_id;\
\
\-- Limpieza\
DROP TRIGGER IF EXISTS dbo.trg_artistas_auditoria;\
DROP TABLE IF EXISTS dbo.aud_artistas;

![](media/media/imagef.png){width="3.854704724409449in"
height="1.6773173665791776in"}

Ejercicio 7:

CREATE OR ALTER TRIGGER dbo.trg_reproducciones_fecha_alta\
ON dbo.reproducciones\
AFTER INSERT\
AS\
BEGIN\
SET NOCOUNT ON;\
\
IF EXISTS (\
SELECT 1\
FROM inserted i\
JOIN dbo.usuarios u ON i.usuario_id = u.usuario_id\
WHERE CAST(i.fecha_hora AS date) \< u.fecha_alta\
)\
BEGIN\
RAISERROR(N\'Hay reproducciones anteriores a la fecha de alta de su
usuario.\', 16, 1);\
ROLLBACK TRANSACTION;\
END\
END;\
GO\
\
\-- Pruebas a), b) y c)\
\-- a)\
INSERT INTO dbo.reproducciones\
(reproduccion_id, usuario_id, cancion_id, fecha_hora,
segundos_escuchados, dispositivo, tipo_contenido)\
VALUES (44, 9, 103, \'2026-09-20 10:00\', 176, N\'Web\', N\'Canción\');\
\
\-- b)\
INSERT INTO dbo.reproducciones\
(reproduccion_id, usuario_id, cancion_id, fecha_hora,
segundos_escuchados, dispositivo, tipo_contenido) VALUES\
(44, 6, 101, \'2026-09-23 09:00\', 185, N\'Smart TV\', N\'Canción\'),\
(45, 10, 113, \'2026-09-20 23:50\', 158, N\'Móvil\', N\'Canción\'),\
(46, 2, 107, \'2026-09-23 10:00\', 198, N\'Web\', N\'Canción\');\
\
\-- c)\
INSERT INTO dbo.reproducciones\
(reproduccion_id, usuario_id, cancion_id, fecha_hora,
segundos_escuchados, dispositivo, tipo_contenido) VALUES\
(44, 6, 101, \'2026-09-23 09:00\', 185, N\'Smart TV\', N\'Canción\'),\
(46, 2, 107, \'2026-09-23 10:00\', 198, N\'Web\', N\'Canción\');\
\
SELECT COUNT(\*) AS filas_reproducciones FROM dbo.reproducciones;

![](media/media/image10.png){width="4.844425853018373in"
height="1.2397561242344708in"}

Ejercicio 8:

Clasificación de reglas:

a\) Segundos no negativos -\> Restricción CHECK.

b\) Usuarios con email único -\> Restricción UNIQUE.

c\) Canción con artista existente -\> Restricción FOREIGN KEY.

d\) Reproducción no anterior a alta de usuario -\> Trigger (involucra
una relación y validación cruzada con otra tabla que requiere consulta
dinámica).

e\) Plan de usuario (Free, Premium, Familiar) -\> Restricción CHECK.

f\) Cambio de país auditado con fecha y autor -\> Trigger (auditoría de
cambios históricos).

g\) Duración de canción no reducible \> 10% de golpe -\> Trigger
(requiere comparar valor previo en deleted y nuevo en inserted).

h\) Título de canción obligatorio -\> Restricción NOT NULL.

Ejercicio 9:

![](media/media/image11.png){width="5.084043088363955in"
height="5.354914698162729in"}

Ejercicio 10:

DROP TABLE IF EXISTS dbo.altas_web;\
DROP TABLE IF EXISTS dbo.altas_web_rechazadas;\
\
CREATE TABLE dbo.altas_web (\
email nvarchar(150) NOT NULL PRIMARY KEY,\
pais char(2) NOT NULL,\
plan_suscripcion nvarchar(20) NOT NULL\
CHECK (plan_suscripcion IN (N\'Free\', N\'Premium\', N\'Familiar\')),\
fecha_registro datetime2(0) NOT NULL DEFAULT SYSDATETIME()\
);\
\
CREATE TABLE dbo.altas_web_rechazadas (\
email nvarchar(150) NULL,\
pais char(2) NULL,\
plan_suscripcion nvarchar(20) NULL,\
motivo nvarchar(60) NOT NULL,\
fecha datetime2(0) NOT NULL DEFAULT SYSDATETIME()\
);\
GO\
\
\-- a) Al insertar el primer lote sin trigger, falla por el CHECK
(\'Family\' y \'Premiun\' no permitidos) generando Msg 547 y dejando 0
filas.\
\
\-- b) Crear trigger INSTEAD OF INSERT:\
CREATE OR ALTER TRIGGER dbo.trg_altas_web_entrada\
ON dbo.altas_web\
INSTEAD OF INSERT\
AS\
BEGIN\
SET NOCOUNT ON;\
\
\-- 1. Normalizar planes\
SELECT\
email,\
pais,\
CASE\
WHEN plan_suscripcion IN (N\'Family\', N\'Familiar\') THEN
N\'Familiar\'\
WHEN plan_suscripcion IN (N\'Gratis\', N\'Free\') THEN N\'Free\'\
ELSE plan_suscripcion\
END AS plan_normalizado\
INTO #lote_norm\
FROM inserted;\
\
\-- 2. Registrar rechazos por plan no reconocido\
INSERT INTO dbo.altas_web_rechazadas (email, pais, plan_suscripcion,
motivo)\
SELECT email, pais, plan_suscripcion, N\'Plan no reconocido\'\
FROM #lote_norm\
WHERE plan_normalizado NOT IN (N\'Free\', N\'Premium\', N\'Familiar\');\
\
\-- 3. Registrar rechazos por email ya registrado en la tabla oficial
altas_web\
INSERT INTO dbo.altas_web_rechazadas (email, pais, plan_suscripcion,
motivo)\
SELECT l.email, l.pais, l.plan_normalizado, N\'Email ya registrado\'\
FROM #lote_norm l\
JOIN dbo.altas_web a ON l.email = a.email\
WHERE l.plan_normalizado IN (N\'Free\', N\'Premium\', N\'Familiar\');\
\
\-- 4. Insertar las filas correctas que pasan las validaciones\
INSERT INTO dbo.altas_web (email, pais, plan_suscripcion)\
SELECT l.email, l.pais, l.plan_normalizado\
FROM #lote_norm l\
WHERE l.plan_normalizado IN (N\'Free\', N\'Premium\', N\'Familiar\')\
AND l.email NOT IN (SELECT email FROM dbo.altas_web);\
\
DROP TABLE IF EXISTS #lote_norm;\
END;\
GO\
\
\-- c) Pruebas con lotes\
INSERT INTO dbo.altas_web (email, pais, plan_suscripcion) VALUES\
(N\'teo.bass@mail.com\', \'ES\', N\'Free\'),\
(N\'ines.wave@mail.com\', \'CO\', N\'Family\'),\
(N\'rober.mx@mail.com\', \'MX\', N\'Premiun\');\
\
INSERT INTO dbo.altas_web (email, pais, plan_suscripcion) VALUES\
(N\'teo.bass@mail.com\', \'ES\', N\'Premium\'),\
(N\'lola.pop@mail.com\', \'ES\', N\'Gratis\');\
\
SELECT email, pais, plan_suscripcion FROM dbo.altas_web ORDER BY email;\
SELECT email, pais, plan_suscripcion, motivo FROM
dbo.altas_web_rechazadas ORDER BY email;

Ejercicio 11:

DROP TABLE IF EXISTS dbo.log_vistas;\
\
CREATE TABLE dbo.log_vistas (\
cambio_id int IDENTITY(1,1) NOT NULL PRIMARY KEY,\
fecha datetime2(0) NOT NULL DEFAULT SYSDATETIME(),\
usuario_bd nvarchar(128) NOT NULL DEFAULT USER_NAME(),\
evento nvarchar(100) NOT NULL,\
vista nvarchar(128) NULL\
);\
GO\
\
\-- a) Trigger DDL a nivel de base de datos\
CREATE OR ALTER TRIGGER trg_ddl_vistas\
ON DATABASE\
AFTER CREATE_VIEW, ALTER_VIEW, DROP_VIEW\
AS\
BEGIN\
SET NOCOUNT ON;\
\
DECLARE \@eventData XML = EVENTDATA();\
\
INSERT INTO dbo.log_vistas (evento, vista)\
VALUES (\
\@eventData.value(\'(/EVENT_INSTANCE/EventType)\[1\]\',
\'nvarchar(100)\'),\
\@eventData.value(\'(/EVENT_INSTANCE/ObjectName)\[1\]\',
\'nvarchar(128)\')\
);\
END;\
GO\
\
\-- Pruebas de DDL\
CREATE VIEW dbo.v_prueba_ddl\
AS\
SELECT usuario_id, nombre_usuario FROM dbo.usuarios;\
GO\
\
CREATE OR ALTER VIEW dbo.v_prueba_ddl\
AS\
SELECT usuario_id, nombre_usuario, pais FROM dbo.usuarios;\
GO\
\
DROP VIEW dbo.v_prueba_ddl;\
GO\
\
\-- Consultar log\
SELECT cambio_id, usuario_bd, evento, vista FROM dbo.log_vistas;\
\
/\*\
b\) Si se borra la tabla dbo.log_vistas pero se deja el trigger activo,
la próxima vez que se intente crear o modificar una vista se producirá
un error de ejecución en SQL Server porque el trigger intentará insertar
en una tabla inexistente, abortando la operación DDL.\
\*/\
\
\-- c) Borrar el trigger de base de datos\
DROP TRIGGER trg_ddl_vistas ON DATABASE;

![](media/media/image12.png){width="4.3964468503937in"
height="1.6252263779527558in"}

Ejercicio 12:

![](media/media/image13.png){width="4.229166666666667in"
height="6.260416666666667in"}
