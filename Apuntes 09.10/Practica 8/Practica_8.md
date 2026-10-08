**Practica 8**

**Ejemplo 1. Subconsulta escalar en WHERE**

1- Aquí sacamos la media de duración de las canciones y la que canción
que más dura en segundos.

![](imagenes/media/image.png)

2-![](imagenes/media/image2.png)

**Ejemplo 2. Subconsulta escalar en SELECT**

1- Para la canción \"Verano en Bucle\" su duración se desvía 47 segundo

Para la canción \"Neón\" su duración se desvía 31 segundos

![](imagenes/media/image3.png)

**Ejemplo 3. Subconsulta de lista con IN (y subconsultas anidadas)**

1-

![](imagenes/media/image4.png)

**Ejemplo 4. Tabla derivada en FROM**

Los usuarios que han escuchado 5 canciones o mas son sofi.trap,juanpi y
alexbeats.

![](imagenes/media/image5.png)

**Ejemplo 5. Subconsulta correlacionada**

![](imagenes/media/image6.png)

**Ejemplo 6. EXISTS**

![](imagenes/media/image7.png)

Ejemplo 7. La trampa de NOT IN con valores NULL

![](imagenes/media/image8.png)

![](imagenes/media/image9.png)

Ejemplo 8. NOT EXISTS como anti-join para la carga incremental

![](imagenes/media/imagea.png)

![](imagenes/media/imageb.png)

**Casos de uso**

**Uber**

- **Descripción del caso**: Uber desarrolló su plataforma global de
  cumplimiento (*Fulfillment Platform*) utilizando Google Cloud Spanner.
  Para optimizar las consultas de lectura a escala masiva y reducir la
  latencia, implementaron un planificador de consultas personalizado que
  hace uso de la cláusula WITH para estructurar tablas temporales
  enfocadas en subconsultas, combinándolo con el método APPLY_JOIN para
  optimizar los flujos de entrada en dichas subconsultas.

- **Enlace oficial**: Puedes leer el caso completo en el [Uber
  Engineering
  Blog](https://www.uber.com/us/en/blog/building-ubers-fulfillment-platform/).

**Meta**

- **Descripción del caso**: En Meta se diseñó e implementó **Presto**,
  un motor de consultas SQL distribuido enfocado en realizar análisis
  interactivos sobre petabytes de datos.

- **Uso de subconsultas**: El motor fue arquitecturado específicamente
  para soportar un amplio subconjunto de ANSI SQL, incluyendo de manera
  nativa subconsultas (*subqueries*), uniones (*joins*) y funciones
  escalares o de agregación complejas.ç

**Ejercicios CTE**

**Ejercicio: Desarrolla el siguiente ejemplo en SQL server 2025 (Desde
SSMS 22).**

Paso 1:

![](imagenes/media/imagec.png)

Paso 2:

![](imagenes/media/imaged.png)\
Paso 3:

![](imagenes/media/imagee.png)

Paso 4:

![](imagenes/media/imagef.png)\
Ejemplo propio:

![](imagenes/media/image10.png)

**Ejemplos resueltos**

**Para cada ejemplo de CTE añade también su equivalente pero usando
Subconsultas.**

Ejemplo 9. CTE simple\
![](imagenes/media/image11.png)

Ejemplo 10. CTE encadenadas como pipeline

![](imagenes/media/image12.png)

Ejemplo 11: Es imposible porque se usa una CTE recursiva

![](imagenes/media/image13.png)

Ejemplo 12: Es imposible hacerlo con subconsulta ya que es una CTE
recursiva

![](imagenes/media/image14.png)

Ejemplo 13:No se puede hacer con subconsulta ya que usa una CTE
recursiva

![](imagenes/media/image15.png)

Ejemplo 14:

Subquery:![](imagenes/media/image16.png)

CTE:

![](imagenes/media/image17.png)

**Parte 02 · Ejercicios de refuerzo**

Ejercicio 1:

![](imagenes/media/image18.png)

Ejercicio 2:

![](imagenes/media/image19.png)

Ejercicio 3:

![](imagenes/media/image1a.png)

Ejercicio 4:

![](imagenes/media/image1b.png)

Ejercicio 5:

![](imagenes/media/image1c.png)

Ejercicio 6:

![](imagenes/media/image1d.png)

Ejercicio 7:

![](imagenes/media/image1e.png)

Ejercicio 8:

![](imagenes/media/image1f.png)

Ejercicio 9:

![](imagenes/media/image20.png)

Ejercicio 10 :

![](imagenes/media/image21.png)

Ejercicio 11

![](imagenes/media/image22.png)

Ejercicio 12:

![](imagenes/media/image23.png)

**Ejemplos Vistas**

Ejemplo 1

**Pregunta de negocio:** en la clase anterior escribimos tipo_contenido
= N\'Canción\' AND segundos_escuchados \>= 30 en casi todas las
consultas. Si mañana Producto decide que el umbral es de 35 segundos,
habría que buscar y cambiar todas las copias. Queremos escribir la regla
una sola vez.

**Paso 1.** Crear la vista con las columnas necesarias (nunca con SELECT
\*, lo veremos en el Ejemplo 8):

![](imagenes/media/image24.png)**Paso 2.** Usarla como si fuera una tabla:

![](imagenes/media/image25.png)

**Paso 3.** Filtrar y ordenar desde fuera, como en cualquier tabla.
Reproducciones válidas de sofi.trap (usuario 4):

![](imagenes/media/image26.png)

**Ejemplo 2:**

**Pregunta de negocio:** el equipo de Atención al cliente necesita
consultar usuarios, pero no debe ver el email (dato personal).

![](imagenes/media/image27.png)

**Ejemplo 3:**

**Pregunta de negocio:** casi todos los informes necesitan la
reproducción válida junto con el usuario, la canción, el artista y el
género. Son cuatro JOIN que todo el mundo repite.

**Paso 1.** Crear una vista que parte de vw_reproducciones_validas (una
vista puede leer de otra vista) y añade el contexto:

![](imagenes/media/image28.png)

**Paso 2.** Con la vista, una pregunta como *\"¿qué artistas escuchan
los usuarios de México?\"* se resuelve sin ningún JOIN:

![](imagenes/media/image29.png)

**Ejemplo 4.** Vista con agregación: indicadores por canción

**Pregunta de negocio:** el equipo de catálogo consulta a diario los
indicadores de cada canción. Deben aparecer todas las canciones, también
las que no tienen ninguna reproducción válida.

**Paso 1.** Crear la vista con LEFT JOIN desde canciones y agregación:

![](imagenes/media/image2a.png)

**Paso 2.** Canciones sin ninguna reproducción válida:

![](imagenes/media/image2b.png)

**Paso 3.** Las 3 canciones con más minutos escuchados

![](imagenes/media/image2c.png)

**Ejemplo 5.** La trampa de ORDER BY en una vista

**Pregunta de negocio:** queremos que el catálogo salga \"siempre
ordenado\" por duración.

**Paso 1.** El primer intento:

![](imagenes/media/image2d.png)

**Paso 2.** El \"truco\" que circula por internet: añadir TOP (100)
PERCENT.

![](imagenes/media/image2e.png)

La vista se crea, pero **el orden no está garantizado**. El optimizador
sabe que TOP (100) PERCENT no filtra nada y descarta el ORDER BY. Puede
que hoy salga ordenada y mañana, con más datos o un índice nuevo, no

**Paso 3.** La forma correcta: la vista no ordena; ordena quien la
consulta.

![](imagenes/media/image2f.png)

**Ejemplo 6**

**Pregunta de negocio:** cada subgénero, a cualquier profundidad, cuenta
para su género principal (hijo directo de Música). La CTE recursiva que
lo resuelve la hemos escrito varias veces. La guardamos como vista para
no volver a escribirla.

**Paso 1.** Una vista puede contener CTE, incluidas las recursivas. La
definición empieza directamente con WITH:

![](imagenes/media/image30.png)

**Paso 2.** Ahora la pregunta *\"reproducciones válidas por género
principal\"* combina dos vistas y una tabla:

![](imagenes/media/image31.png)

**Ejemplo 7**

**Contexto de ingeniería de datos:** antes de modificar una tabla hay
que saber qué objetos dependen de ella. Es el **análisis de impacto**, y
SQL Server guarda la información necesaria en sus vistas de catálogo.

**Paso 1.** Listar las vistas de la base de datos:

![](imagenes/media/image32.png)

**Paso 2.** Ver la definición de una vista:

![](imagenes/media/image33.png)

Devuelve, línea a línea, el texto completo del CREATE OR ALTER VIEW. En
SSMS 22 también se obtiene con clic derecho sobre la vista → **Script
View as** → **CREATE To**.

**Paso 3.** ¿Qué objetos dependen de la tabla reproducciones?

![](imagenes/media/image34.png)

**Paso 4.** Solo aparecen las dependencias **directas**. Para seguir la
cadena hay que preguntar por la vista:

![](imagenes/media/image35.png)

**Ejemplo 8**. La trampa de SELECT \* en una vista

**Contexto:** SQL Server guarda la lista de columnas de la vista **en el
momento de crearla**. Si después cambia la tabla, la vista no se entera.

**Paso 1.** Preparar una copia de artistas para no tocar las tablas del
caso y crear sobre ella una vista con SELECT \*

![](imagenes/media/image36.png)**Paso 2.** Añadir una columna a la tabla
y volver a consultar la vista:

![](imagenes/media/image37.png)

**Paso 3.** Refrescar los metadatos de la vista:

![](imagenes/media/image38.png)

**Paso 4.** Limpiar los objetos de la demostración:

![](imagenes/media/image39.png)

**Ejemplo 9**

**Pregunta de negocio:** el equipo de conversión trabaja solo con
usuarios Free.

**Paso 1.** Crear la vista sin CHECK OPTION y consultarla:

![](imagenes/media/image3a.png)

**Paso 2.** Cambiar el plan de nachox **a través de la vista**, dentro
de una transacción:

![](imagenes/media/image3b.png)

**Paso 3.** Añadir WITH CHECK OPTION y repetir el mismo UPDATE:

![](imagenes/media/image3c.png)

**Paso 4.** Los cambios que mantienen la fila dentro de la vista sí se
permiten:

![](imagenes/media/image3d.png)

**Ejemplo10**

**Paso 1.** Intentar renombrar una canción a través de vw_kpi_cancion,
que tiene GROUP BY:

![](imagenes/media/image3e.png)

**Paso 2.** Intentar cambiar a la vez el título (tabla canciones) y el
artista (tabla artistas) a través de vw_reproducciones_detalle:

![](imagenes/media/image3f.png)

**Ejemplo 11**

**Pregunta de negocio:** el catálogo que consume la app de los sellos no
puede romperse porque alguien cambie una tabla sin avisar.

**Paso 1.** Primer intento, con SELECT \*:

![](imagenes/media/image40.png)

**Paso 2.** Segundo intento, con columnas explícitas pero el nombre de
la tabla sin esquema:

![](imagenes/media/image41.png)

**Paso 3.** La versión correcta:

Hay 13 filas porque Latido y Sin Cobertura no tienen ninguna
reproducción válida (una vista indexada no admite LEFT JOIN para
incluirlas).

**Paso 3.** Consultarla con NOEXPAND:

![](imagenes/media/image42.png)

**Paso 4.** Comprobar que el resultado guardado se mantiene solo. Latido
no tiene reproducciones válidas; insertamos una dentro de una
transacción:

![](imagenes/media/image43.png)

**Parte 2 : Ejercicios de refuerzo**

Todos los ejercicios se resuelven sobre SonoraDB con el entorno
preparado al inicio de la clase (43 reproducciones y 10 usuarios) y las
vistas de la teoría ya creadas. Recuerda: una reproducción es válida si
es de tipo Canción y tiene al menos 30 segundos escuchados. Los
ejercicios que modifican datos se hacen dentro de BEGIN TRAN \...
ROLLBACK, ejecutando cada bloque separado por GO de uno en uno.

**Ejercicio 1**

El equipo comercial vende los huecos publicitarios y quiere una vista
dbo.vw_anuncios con las reproducciones de tipo Anuncio: identificador de
reproducción, usuario, fecha y hora, y dispositivo. Después, consulta la
vista para obtener cuántos anuncios se han emitido por dispositivo y a
cuántos usuarios distintos. Ordena por número de anuncios descendente y
por dispositivo.

![](imagenes/media/image44.png)

**Ejercicio2**

Crea la vista dbo.vw_usuarios_pago con los usuarios de los planes
Premium y Familiar, sin la columna email. Consulta la vista ordenando
por fecha de alta.

![](imagenes/media/image45.png)

**Ejercicio 3**

Producto estudia por qué los usuarios saltan canciones. Crea la vista
dbo.vw_saltos con las reproducciones de tipo Canción de menos de 30
segundos: identificador, usuario, canción, fecha y hora, y segundos
escuchados. Después, consulta la vista uniéndola con usuarios y
canciones para mostrar el nombre de usuario, el título, los segundos
escuchados y la fecha y hora, ordenado por fecha y hora.

![](imagenes/media/image46.png)

**Ejercicio 4**

El equipo editorial necesita una ficha de catálogo. Crea la vista
dbo.vw_catalogo_detalle con el identificador y el título de la canción,
el nombre del artista (artista), el país del artista (pais_artista), el
nombre del género (genero), la duración en segundos (duracion_seg) y la
duración en minutos con un decimal (duracion_min). Consulta las
canciones de artistas españoles ordenadas por título. ¿Por qué no
aparece Sara Cometa, que es española?

![](imagenes/media/image47.png)

**Ejercicio 5**

Un compañero ha intentado crear esta vista para el equipo de producto y
no consigue que funcione:

CREATE VIEW dbo.vw_canciones_por_dispositivo\
AS\
SELECT dispositivo, COUNT(\*)\
FROM dbo.reproducciones\
WHERE tipo_contenido = N\'Canción\'\
GROUP BY dispositivo\
ORDER BY COUNT(\*) DESC;

Explica los dos problemas, corrige la vista (la columna del conteo debe
llamarse reproducciones) y escribe la consulta que la usa ordenada de
más a menos reproducciones.

**Explicacion:**\
No se puede usar un order by cuando creamos una vista y le faltaba el
alias al count(\*)

![](imagenes/media/image48.png)

**Ejercicio 6**

Crea la vista dbo.vw_kpi_usuario con una fila por usuario, **incluidos
los que no tienen actividad**: identificador, nombre de usuario, plan,
país, número de reproducciones válidas (reproducciones_validas), minutos
escuchados con un decimal (minutos) y fecha y hora de su última
reproducción válida (ultima_reproduccion_valida). Reutiliza
dbo.vw_reproducciones_validas. Después, con dos consultas sobre la
vista:

![](imagenes/media/image49.png)

a\) Obtén los usuarios sin ninguna reproducción válida.

![](imagenes/media/image4a.png)

b\) Obtén los usuarios de pago ordenados por minutos de mayor a menor.

![](imagenes/media/image4b.png)

**Ejercicio 7**

Recursos Humanos consulta el organigrama varias veces por semana. Guarda
la CTE recursiva del organigrama en la vista dbo.vw_organigrama con el
identificador, el nombre, el puesto, el nivel (el CEO es nivel 0) y la
ruta desde el CEO (Irene Salas \> Tomás Vidal \> \...). Con la vista:

![](imagenes/media/image4c.png)

a\) Obtén las personas que dependen, directa o indirectamente, de Raúl
Benet, ordenadas por nombre.

![](imagenes/media/image4d.png)

b\) Obtén cuántos empleados hay en cada nivel.

![](imagenes/media/image4e.png)

**Ejercicio 8**

El equipo de lanzamientos solo debe gestionar canciones publicadas en
2026. Crea la vista dbo.vw_canciones_2026 con todas las columnas de
canciones (escritas de forma explícita), filtrada por fecha_lanzamiento
\>= \'2026-01-01\' y con WITH CHECK OPTION. Antes de ejecutar las
siguientes sentencias, **predice** el resultado de cada una. Después,
ejecútalas una a una dentro de una transacción y deshaz los cambios al
final

A-.

![](imagenes/media/image4f.png)

b-

![](imagenes/media/image50.png)

c-![](imagenes/media/image51.png)

d-![](imagenes/media/image52.png)e-![](imagenes/media/image53.png)

**Ejercicio 9**

Usando la vista dbo.vw_catalogo_detalle del Ejercicio 4, que une
canciones, artistas y generos, predice qué ocurre con cada sentencia.
Después ejecútalas una a una dentro de una transacción (separadas por
GO) y, antes del ROLLBACK, consulta las canciones cuyo artista empiece
por Luna Roja

![](imagenes/media/image54.png)

![](imagenes/media/image55.png)

![](imagenes/media/image56.png)

![](imagenes/media/image57.png)

![](imagenes/media/image58.png)

### **Ejercicio 10**

Un compañero quiere proteger la ficha de artistas con SCHEMABINDING,
pero su vista no se crea:

CREATE OR ALTER VIEW dbo.vw_artistas_ficha

WITH SCHEMABINDING

AS

SELECT \*

FROM artistas AS a

JOIN dbo.generos AS g ON g.genero_id = a.genero_id;

a\) Identifica los tres problemas y corrige la vista para que devuelva
el identificador del artista, su nombre (artista), su país y el nombre
de su género (genero). Consulta los artistas españoles ordenados por
nombre.

![](imagenes/media/image59.png)

b\) Intenta ampliar la columna nombre de artistas a nvarchar(150). ¿Qué
ocurre y por qué aparecen dos vistas en los mensajes?

![](imagenes/media/image5a.png)

Esto sucede gracias a la cláusula WITH SCHEMABINDING. Esta opción
\"bloquea\" la estructura (el esquema) de las tablas base

c\) Con sys.dm_sql_referencing_entities, obtén las vistas que dependen
directamente de dbo.artistas, ordenadas por nombre. ¿Cuáles de ellas
impiden el cambio del apartado b) y cuáles no? ¿Por qué?

![](imagenes/media/image5b.png)

Las vistas vw_artistas_ficha y vw_catalogo_canciones impiden cambios

**Ejercicio 11**

El panel de dispositivos de Producto se refresca cada minuto. Un
compañero ha preparado esta vista para materializarla, pero al crear el
índice SQL Server la rechaza:

**DROP VIEW IF EXISTS dbo.vw_ix_consumo_dispositivo;**\
**GO**\
\
**CREATE VIEW dbo.vw_ix_consumo_dispositivo**\
**WITH SCHEMABINDING**\
**AS**\
**SELECT dispositivo,**\
**AVG(segundos_escuchados) AS media_segundos**\
**FROM dbo.reproducciones**\
**WHERE tipo_contenido = N\'Canción\'**\
**AND segundos_escuchados \>= 30**\
**GROUP BY dispositivo;**\
**GO**\
\
**CREATE UNIQUE CLUSTERED INDEX IX_vw_ix_consumo_dispositivo**\
**ON dbo.vw_ix_consumo_dispositivo (dispositivo);**

a\) Explica por qué falla y corrígela para que guarde el número de
reproducciones válidas (reproducciones_validas) y los segundos totales
(segundos) por dispositivo. Crea el índice.

**Falla porque las vistas no aceptan la funcion AVG()**

![](imagenes/media/image5c.png)

b\) Consulta la vista con NOEXPAND calculando los minutos y la media de
segundos por reproducción, ambos con un decimal. Ordena por
reproducciones descendente y por dispositivo.

![](imagenes/media/image5d.png)

-c) Dentro de una transacción, inserta la reproducción 44 (usuario 6,
canción 102, \'2026-09-22 21:00\', 201 segundos, Smart TV, Canción),
consulta la fila de Smart TV de la vista y deshaz el cambio.

![](imagenes/media/image5e.png)

**Parte 03. Caso de estudio Sonora: las vistas para el cuadro de mando**

**Requerimiento 1:**

Crea la vista dbo.vw_bi_hechos_reproduccion: **una fila por reproducción
válida** con todo lo que el cuadro de mando necesita para filtrar y
agrupar sin hacer ningún JOIN en Power BI: identificador de la
reproducción, fecha (solo el día, sin hora), fecha y hora, identificador
y nombre del usuario, país del usuario, plan, título de la canción,
artista, género, género principal, dispositivo y segundos escuchados.

La vista debe ser independiente de las vistas creadas en clase (solo lee
tablas) y debe resolver el género principal internamente. Comprueba que
tiene exactamente una fila por reproducción válida y entrega el resumen
por país del usuario: reproducciones, oyentes distintos y minutos con un
decimal.

![](imagenes/media/image5f.png)

**Requerimiento 2**

Crea la vista dbo.vw_bi_kpi_diario con una fila por día: reproducciones
válidas, oyentes distintos y minutos escuchados con un decimal. Debe
construirse sobre la vista del Requerimiento 1. Entrega la consulta que
usará Power BI para mostrar la semana de análisis, ordenada por fecha.

![](imagenes/media/image60.png)

**Requerimiento 3:**

Crea la vista dbo.vw_bi_kpi_genero_principal con el acumulado histórico
de cada género principal: reproducciones válidas, oyentes distintos y
minutos con un decimal. Deben aparecer los cuatro géneros principales
aunque alguno no tenga actividad. Entrega la consulta ordenada por
reproducciones de mayor a menor.

![](imagenes/media/image61.png)

**Requerimiento 4**

**Solicitado por:** equipo de relación con sellos

Los sellos quieren saber qué canciones \"enganchan\" y cuáles se saltan.
Crea la vista dbo.vw_bi_rendimiento_canciones con todas las canciones
del catálogo: título, artista, fecha de lanzamiento, reproducciones
totales de la canción (válidas o no), reproducciones válidas, saltos y
**tasa de salto** (porcentaje de saltos sobre el total, con un decimal).
Una canción sin reproducciones debe aparecer con tasa NULL, no con un
error de división entre cero. Entrega la consulta de las canciones con
algún salto, ordenadas por tasa de salto descendente.

![](imagenes/media/image62.png)

**Requerimiento 5**

**Solicitado por:** Laura Gil (Marketing)

El equipo de Marketing LATAM tiene que poder corregir el plan y el país
de sus usuarios, pero nunca ver emails ni tocar usuarios de otros
mercados, ni siquiera por error. Crea la vista dbo.vw_usuarios_latam (no
lleva el prefijo vw_bi\_ porque no es para el cuadro de mando, sino para
mantenimiento) con identificador, nombre de usuario, país, plan y fecha
de alta de los usuarios LATAM, y garantiza que ninguna modificación
hecha a través de ella pueda sacar a un usuario del ámbito LATAM.

Entrega el listado de la vista ordenado por país y nombre, y demuestra
dentro de una transacción que se deshace al final:

![](imagenes/media/image63.png)

- a\) Que se puede cambiar el plan de nachox a Premium.

- b\) Que no se puede cambiar el país de juanpi a ES.

- c\) Que un intento de modificar a marta_rock (España) a través de la
  vista no afecta a ninguna fila.

![](imagenes/media/image64.png)

**Requerimiento 6**

**Solicitado por:** Carmen Lozano (Data Analyst) y Hugo Marín (Backend
Lead)

La página principal del cuadro de mando muestra el consumo por país y
plan, y Carmen no quiere que deje de funcionar porque alguien cambie una
tabla sin avisar. Crea la vista dbo.vw_bi_consumo_pais_plan **enlazada
al esquema** con el país del usuario, el plan, las reproducciones
válidas y los minutos con un decimal. Entrega la consulta ordenada por
minutos de mayor a menor.

Después, responde a Hugo: Backend quiere lanzar el plan Premium
Estudiante Anual (24 caracteres) y necesita ampliar
usuarios.plan_suscripcion de nvarchar(20) a nvarchar(30). Ejecuta el
ALTER TABLE, explica qué ocurre y describe los pasos para hacer el
cambio sin dejar el cuadro de mando roto.

![](imagenes/media/image65.png)

![](imagenes/media/image66.png)

![](imagenes/media/image67.png)

![](imagenes/media/image68.png)

![](imagenes/media/image69.png)

**Requerimiento 7**

**Solicitado por:** Raúl Benet (Data)

Raúl quiere saber qué habría que tocar si un día cambia la regla de
reproducción válida. Con sys.dm_sql_referencing_entities, obtén:

- a\) Las vistas vw_bi\_ que leen directamente la tabla
  dbo.reproducciones.

![](imagenes/media/image6a.png)

- b\) Las vistas que leen directamente dbo.vw_bi_hechos_reproduccion.

![](imagenes/media/image6b.png)
