# Laboratorio 03: Crear y organizar objetos en Unity Catalog

**Entorno:** Azure Databricks (Lakeside University)

## 1. Creación del catálogo y de los esquemas Medallion

*Evidencia de la creación del catálogo principal y de los esquemas siguiendo la convención de nombres de Unity Catalog (bronze, silver, gold, etc.).*

![Creación del catálogo](media/media/image.png)

![Creación de los esquemas Medallion](media/media/image2.png)

## 2. Tablas administradas con restricciones (PK y FK)

*Evidencia de la creación de las tablas de estudiantes, cursos y matriculaciones con sus respectivas Primary Keys y Foreign Keys.*

![Creación de tablas con restricciones](media/media/image3.png)

> **Nota:** he tenido que usar el catálogo creado automáticamente por Azure, ya que en el catálogo que creé yo no funcionaba: nuestra suscripción no tiene los permisos suficientes.

![Tabla de estudiantes](media/media/image4.png)

![Tabla de cursos](media/media/image5.png)

![Tabla de matriculaciones](media/media/image6.png)

![Comprobación de las tablas](media/media/image7.png)

## 3. Creación de vistas estándar y materializadas

*Evidencia de la vista estándar para consultas analíticas y de la vista materializada (`vw_department_enrollment_stats` u otra).*

![Vista estándar](media/media/image8.png)

![Vista materializada](media/media/image9.png)

![Consulta sobre las vistas](media/media/imagea.png)

## 4. Volumen administrado y carga de archivo CSV

*Evidencia de la creación del volumen administrado y de la carga correcta del archivo de datos CSV en él.*

![Creación del volumen administrado](media/media/imageb.png)

![Carga del archivo CSV](media/media/imagec.png)

![Archivo CSV en el volumen](media/media/imaged.png)

## 5. Función escalar SQL (clasificación de notas)

*Evidencia de la función SQL reutilizable creada para clasificar las calificaciones de los alumnos.*

![Creación de la función escalar](media/media/imagee.png)

![Uso de la función escalar](media/media/imagef.png)

## 6. Uso de ALTER y etiquetas de gobernanza (tags)

*Evidencia de los comandos `ALTER` utilizados para extender las tablas y de la aplicación de etiquetas de gobernanza en los objetos.*

![Comandos ALTER](media/media/image10.png)

![Aplicación de etiquetas](media/media/image11.png)

![Etiquetas en Catalog Explorer](media/media/image12.png)

![Etiquetas en Catalog Explorer (continuación)](media/media/image13.png)
