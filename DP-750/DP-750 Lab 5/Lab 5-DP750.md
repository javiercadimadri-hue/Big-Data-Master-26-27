# Laboratorio 05: Gobernanza de objetos en Unity Catalog

**Compañía:** AutoSphere AG (plataforma de datos de vehículos conectados)

**Plataforma:** Azure Databricks (Unity Catalog)

## 1. Creación de objetos y clasificación mediante comentarios y etiquetas (tags)

Evidencia de la creación del catálogo y del esquema de gobernanza, así como de las tablas de telemetría y registros configuradas con metadatos descriptivos y etiquetas corporativas.

![Creación del catálogo y el esquema](media/media/image.png)

![Creación de las tablas](media/media/image2.png)

![Comentarios y etiquetas aplicados](media/media/image3.png)

## 2. Políticas de retención de Delta Lake y operación VACUUM

Evidencia de la configuración de la retención del log de Delta Lake y de la ejecución de la operación `VACUUM` para cumplir con las políticas de minimización de datos.

![Configuración de la retención](media/media/image4.png)

![Propiedades de la tabla](media/media/image5.png)

![Ejecución de VACUUM](media/media/image6.png)

![Resultado de VACUUM](media/media/image7.png)

## 3. Visualización gráfica del linaje de datos en Catalog Explorer

Evidencia de la inspección visual del grafo de linaje (*See Lineage Graph*) a nivel de tabla y de columna dentro de Catalog Explorer.

![Acceso al linaje en Catalog Explorer](media/media/image8.png)

![Grafo de linaje a nivel de tabla](media/media/image9.png)

![Grafo de linaje a nivel de columna](media/media/imagea.png)

![Detalle del linaje](media/media/imageb.png)

## 4. Consulta programática de las tablas de linaje del sistema

Evidencia de las consultas SQL ejecutadas sobre las tablas del sistema (`system.access.table_lineage` y `system.access.column_lineage`) para rastrear dependencias de forma automatizada.

![Consulta sobre las tablas de linaje](media/media/imagec.png)

## 5. Auditoría de accesos a datos mediante registros del sistema

Evidencia de la consulta realizada sobre la tabla de auditoría del sistema (`system.access.audit`) para supervisar los accesos y eventos de seguridad sobre los objetos de datos.

> **Nota:** no he podido completar esta parte porque no tenía permisos suficientes para acceder a `system.access.audit`.

## 6. Limpieza de recursos (cleanup)

Evidencia de la eliminación y purga de los objetos de prueba creados durante el laboratorio para mantener limpio el entorno de trabajo.

![Limpieza de recursos](media/media/imaged.png)
