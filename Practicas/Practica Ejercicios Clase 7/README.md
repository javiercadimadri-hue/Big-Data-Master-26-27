# Ejercicios Clase 7

## Ejercicio 1 — Clasifica cada fuente

Clasifica cada fuente como estructurada, semiestructurada o no estructurada y justifica tu respuesta:

| # | Fuente | Clasificación | Justificación |
|---|--------|---------------|---------------|
| 1 | Exportación diaria del ERP de compras en CSV | Estructurada | Sus columnas vienen separadas por comas |
| 2 | Lecturas de temperatura de las cámaras frigoríficas enviadas cada 30 segundos en JSON | Semiestructurada | Viene en JSON |
| 3 | Grabaciones MP3 del servicio de atención al cliente | No estructurada | No tiene ningún tipo de estructura |
| 4 | Tabla Empleados de la base de datos de RR. HH. | Estructurada | Está ordenada |
| 5 | Logs de acceso de la tienda online | Semiestructurada | No llega a tener un orden completo |
| 6 | Fotografías de los lineales tomadas por los reponedores | No estructurada | No tiene ningún tipo de orden |

---

## Ejercicio 2 — Elige el formato

Para cada escenario de Grupo Alimenta, elige el formato más adecuado y justifica la decisión:

1. **Un proveedor pequeño nos envía cada semana su tarifa de precios y solo sabe trabajar con Excel.**
   → **CSV**, ya que es el formato más compatible.
2. **Almacenar 5 años de líneas de ticket para que los analistas estudien la estacionalidad de ventas por familia de producto.**
   → Porque maneja grandes volúmenes de datos de manera rápida.
3. **Tabla de socios de fidelización que se actualiza a diario y sobre la que el delegado de protección de datos exige poder ver cómo estaba hace un mes.**
   → **Delta Lake**, porque permite consultar el estado de la base de datos en cualquier punto del tiempo.
4. **Flujo continuo de lecturas de temperatura de las cámaras frigoríficas.**
   → **Avro**, porque son datos semiestructurados.
5. **Recepción de pedidos de compra con un gran proveedor que usa EDI.**
   → **XML**, porque usan EDI.

---

## Ejercicio 3 — OLTP u OLAP

Indica si cada necesidad corresponde a un sistema transaccional o analítico:

| # | Necesidad | Sistema |
|---|-----------|---------|
| 1 | Aplicar un cupón de descuento en la caja | OLTP (transaccional) |
| 2 | Calcular la evolución de las ventas de productos ecológicos en los últimos 3 años | OLAP (analítico) |
| 3 | Consultar si queda aceite de oliva en la tienda de Valencia ahora mismo | OLTP (transaccional) |
| 4 | Detectar qué tiendas tienen más roturas de stock los lunes | OLAP (analítico) |
| 5 | Actualizar la dirección de entrega de un pedido online en curso | OLTP (transaccional) |

---

## Ejercicio 4 — ¿Qué rol es responsable?

| # | Situación | Rol |
|---|-----------|-----|
| 1 | El informe de ventas lleva dos días sin actualizarse porque ha fallado la carga nocturna | Ingeniero de datos |
| 2 | Hay que restaurar la base de datos de la tienda online tras un borrado accidental | DBA |
| 3 | Dirección quiere un nuevo gráfico de margen por familia de producto en el cuadro de mando | Analista de datos |
| 4 | Atención al cliente quiere un asistente que responda "¿cuándo llega mi pedido?" | Ingeniero de IA |
| 5 | Hay que enmascarar los teléfonos de los socios antes de que lleguen a la capa analítica | Ingeniero de datos |
| 6 | Marketing quiere saber qué socios tienen mayor probabilidad de dejar de comprar en los próximos 3 meses | Analista de datos |
| 7 | Se debe decidir si la plataforma se construye en Fabric, en Databricks o combinando ambos | Arquitecto de datos |
| 8 | Dos departamentos presentan en el comité cifras distintas de "venta neta" para el mismo mes | Analytics Engineer |

---

## Ejercicio 5 — Arquitecturas de capas

**Enunciado:** Investiga y arma un diagrama de arquitectura de capas (como el de la sección 8) con cada una de estas tecnologías:

- Databricks (no Azure Databricks)
- Microsoft Fabric (todo enteramente dentro de Fabric)
- AWS
- GCP
- Herramientas Open Source (la más importante de todas)
- ¿Y qué pasa con Snowflake, dbt y DuckDB? ¿En qué casos se utilizan? ¿En qué capas se pueden incluir o con cuáles otras tecnologías se puede combinar? Crear al menos 3 diagramas para este caso.

### 1. Arquitectura Databricks

**Gobierno transversal:** Unity Catalog para la gobernanza unificada, catálogo de datos, linaje y control de acceso.

| Capa | Tecnologías |
|------|-------------|
| 1. Ingesta | Auto Loader y Delta Live Tables |
| 2. Almacenamiento | Delta Lake |
| 3. Procesamiento y transformación | Motor distribuido de Apache Spark y flujos de Delta Live Tables |
| 4. Analítica y modelado | Databricks SQL Warehouses, MLflow y Feature Store |
| 5. Consumo | Databricks Dashboards |

> **Caso de éxito:** Unilever unificó sus fuentes globales migrando a Unity Catalog y automatizando sus flujos con Delta Lake.

### 2. Arquitectura Microsoft Fabric

**Gobierno transversal:** Microsoft Purview para gobernanza nativa, catálogo, etiquetas de confidencialidad y linaje.

| Capa | Tecnologías |
|------|-------------|
| 1. Ingesta | Data Factory Pipelines, Dataflows Gen2 y Eventstreams |
| 2. Almacenamiento | OneLake |
| 3. Procesamiento y transformación | Fabric Data Engineering con Apache Spark, Synapse Notebooks y Dataflows Gen2 |
| 4. Analítica y modelado | Fabric Data Warehouse y Fabric Lakehouse |
| 5. Consumo | Power BI, OneLake, Fabric IQ y Copilot |

> **Caso de éxito:** Porsche Cup Brasil integró la telemetría de 75 coches de carreras en tiempo real mediante Eventstreams y OneLake.

### 3. Arquitectura AWS (Amazon Web Services)

**Gobierno transversal:** AWS Lake Formation y Amazon DataZone para seguridad a nivel de fila/columna, catálogo de datos y gobierno centralizado.

| Capa | Tecnologías |
|------|-------------|
| 1. Ingesta | Amazon Kinesis, AWS Glue AppFlow y Amazon MSK |
| 2. Almacenamiento | Amazon S3 |
| 3. Procesamiento y transformación | AWS Glue ETL y Amazon EMR (Apache Spark y Presto) |
| 4. Analítica y modelado | Amazon Redshift Serverless |
| 5. Consumo | Amazon QuickSight, Amazon SageMaker |

> **Caso de éxito:** BMW Group construyó su Cloud Data Hub sobre AWS S3, Glue y Redshift para procesar la telemetría global de millones de vehículos conectados.

### 4. Arquitectura GCP (Google Cloud Platform)

**Gobierno transversal:** Dataplex y Google Data Catalog para gobernanza de datos distribuida, gestión de calidad y catálogo central.

| Capa | Tecnologías |
|------|-------------|
| 1. Ingesta | Cloud Pub/Sub |
| 2. Almacenamiento | Google Cloud Storage (GCS) y BigLake |
| 3. Procesamiento y transformación | Cloud Dataflow (basado en Apache Beam), Cloud Dataproc |
| 4. Analítica y modelado | BigQuery |
| 5. Consumo | Looker, Looker Studio, Vertex AI |

> **Caso de éxito:** Spotify migró su infraestructura de datos a GCP procesando más de 20.000 millones de eventos diarios con Pub/Sub, Dataflow y BigQuery para generar sus listas de reproducción personalizadas.

### 5. Arquitectura Open Source (código abierto)

**Gobierno transversal:** OpenMetadata o Apache Atlas para la gestión unificada del catálogo de datos, linaje y políticas de seguridad.

| Capa | Tecnologías |
|------|-------------|
| 1. Ingesta | Apache Kafka |
| 2. Almacenamiento | MinIO |
| 3. Procesamiento y transformación | Apache Spark (herramienta principal) |
| 4. Analítica y modelado | Trino |
| 5. Consumo | Apache Superset y Metabase |

### 6. Análisis especial: Snowflake, dbt y DuckDB

| Herramienta | Uso | Capas | Combinación |
|-------------|-----|-------|-------------|
| **Snowflake** | Data Cloud SaaS para consolidación de Data Warehouse | Almacenamiento, Cómputo y Analítica | Ingesta con Airbyte/Fivetran, transformación con dbt y consumo con Power BI/Tableau |
| **dbt** | Transformación y modelado SQL con buenas prácticas de código | Transformación y Modelado | Se ejecuta dentro de Snowflake, BigQuery, Databricks, DuckDB o Redshift |
| **DuckDB** | Motor analítico OLAP local y rápido sin gestión de servidor | Procesamiento local y almacenamiento en archivos Parquet | dbt-duckdb, Python, MotherDuck y Streamlit |

#### Tres flujos combinados

**Flujo 1: Modern Data Stack (SaaS clásico)**

| Ingesta | Almacenamiento | Transformación | Analítica | Consumo |
|---------|----------------|----------------|-----------|---------|
| Airbyte | Snowflake | dbt Cloud | Snowflake Gold | Power BI / Lightdash |

**Flujo 2: Lakehouse híbrido (Databricks + Snowflake + dbt)**

| Ingesta | Almacenamiento | Transformación | Analítica | Consumo |
|---------|----------------|----------------|-----------|---------|
| Databricks Auto Loader | Databricks Delta Lake | dbt | Snowflake | Power BI / Tableau |

**Flujo 3: Arquitectura ligera (DuckDB + dbt + MotherDuck)**

| Ingesta | Almacenamiento | Transformación | Analítica | Consumo |
|---------|----------------|----------------|-----------|---------|
| Parquet / APIs REST | S3 / Local (.parquet) | dbt-duckdb | DuckDB / MotherDuck | Streamlit / Evidence |

---

## Sección 10: Caso práctico — Plataforma de datos de Grupo Alimenta

### Contexto

Grupo Alimenta quiere tres cosas:

1. Un cuadro de mando de ventas, margen y roturas de stock por tienda y familia de producto.
2. Un modelo de previsión de demanda de productos frescos para reducir la merma.
3. Un asistente para atención al cliente que responda sobre el estado de los pedidos online.

**Fuentes disponibles:**

| Fuente | Tecnología | Tipo de dato | Frecuencia |
|--------|------------|--------------|------------|
| TPV de tiendas y ERP de compras | Azure SQL Database | Estructurado | Cambios continuos |
| App de fidelización | Azure Cosmos DB (JSON) | Semiestructurado | Eventos continuos |
| Sensores de cámaras frigoríficas | Dispositivos IoT | Semiestructurado (streaming) | Cada 30 segundos |
| Tarifas de proveedores | CSV por SFTP | Estructurado | Semanal |
| Facturas de proveedores | PDF escaneados | No estructurado | Por factura |
| Meteorología y festivos | API pública | Semiestructurado | Diario |

### Tareas

1. **Clasificación.** Clasifica cada fuente (estructurada, semiestructurada, no estructurada) e indica si es OLTP, fichero o stream.
2. **Arquitectura.** Dibuja una arquitectura con capas Bronze, Silver y Gold. Indica qué servicio de Azure usarías en cada paso y justifica si optas por Fabric, Databricks u otro stack.
3. **Formatos.** Indica el formato de almacenamiento de cada capa y por qué.
4. **Modelo Gold.** Diseña el esquema en estrella de ventas: tabla de hechos, granularidad, medidas y al menos cuatro dimensiones.
5. **Roles.** Asigna cada paso de la arquitectura a uno de los siete roles vistos, incluyendo arquitecto de datos, analytics engineer y científico de datos.
6. **Métricas.** Como analytics engineer, redacta la definición oficial de "rotura de stock" y dos pruebas de calidad que aplicarías a la tabla Gold.
7. **Ciencia de datos.** Indica qué tablas y variables necesitaría el científico de datos para el modelo de previsión de demanda y cómo escribirías sus predicciones de vuelta en la plataforma.
8. **Gobierno.** Los datos de socios incluyen nombre, teléfono y correo. Explica qué harías en cada capa y qué papel juega Purview.
9. **IA.** Explica qué datos necesitaría el ingeniero de IA para construir el asistente en Foundry y qué requisitos de calidad le exigirías como ingeniero de datos.

---

### Tarea 1 — Clasificación

| Fuente | Tipo | Categoría |
|--------|------|-----------|
| TPV de tiendas y ERP de compras (Azure SQL Database) | Estructurado | OLTP (sistema transaccional operativo en tiempo real) |
| App de fidelización (Azure Cosmos DB - JSON) | Semiestructurado | Stream / eventos continuos (flujo de interacción de usuarios) |
| Sensores de cámaras frigoríficas (dispositivos IoT) | Semiestructurado | Stream (emisión de métricas cada 30 segundos) |
| Tarifas de proveedores (CSV por SFTP) | Estructurado | Fichero (carga por lotes / batch semanal) |
| Facturas de proveedores (PDF escaneados) | No estructurado | Fichero (ingesta por archivo generado) |
| Meteorología y festivos (API pública JSON) | Semiestructurado | Fichero / API (consulta por lotes diaria) |

### Tarea 2 — Arquitectura

He elegido **Databricks** ya que es una opción mucho más barata y puntera en el mercado actualmente y porque funciona mejor en el procesamiento masivo en streaming.

**Diseño de la arquitectura por capas:**

| Capa | Servicios |
|------|-----------|
| Ingesta y conexión | Azure Event Hubs, Azure Data Factory |
| Bronze (inmutabilidad y datos en bruto) | Azure Data Lake Storage Gen2 (ADLS Gen2) |
| Silver (limpieza y transformación) | Azure Databricks |
| Gold (modelo de negocio y consumo) | Azure Databricks (Delta Live Tables / SQL Warehouses) |
| Consumo e inteligencia | Power BI, Azure AI Foundry / OpenAI, Databricks / MLflow |

### Tarea 3 — Formatos

| Capa | Formato |
|------|---------|
| Bronze | Formatos nativos de origen (JSON, CSV, PDF, Avro para streaming) |
| Silver | Delta Lake (ficheros Parquet con log de transacciones) |
| Gold | Delta Lake / tablas Delta optimizadas |

### Tarea 4 — Modelo Gold (esquema en estrella)

**Tabla de hechos: `Ventas`**

- **Granularidad:** una fila por cada producto vendido en cada ticket.
- **Medidas:**
  - Unidades vendidas
  - Dinero total vendido
  - Beneficio / margen
  - Indicador de rotura de stock (Sí/No)

**Dimensiones:**

1. **Producto:** nombre, familia de producto y si es fresco o no.
2. **Tienda:** nombre de la tienda y ciudad.
3. **Fecha:** día, mes, año y si era festivo.
4. **Socio:** ID del socio y nivel de fidelidad.

### Tarea 5 — Roles

| # | Rol | Responsabilidad |
|---|-----|-----------------|
| 1 | Arquitecto de datos | Define la arquitectura en Azure, elige el stack (Databricks) |
| 2 | DBA (Administrador de Bases de Datos) | Gestiona los accesos y asegura el rendimiento de las fuentes operacionales origen (Azure SQL y Azure Cosmos DB) |
| 3 | Ingeniero de datos | Construye los pipelines de ingesta en Data Factory, programa las transformaciones en Databricks para mover los datos de Bronze a Silver |
| 4 | Analytics Engineer | Diseña el modelo en estrella de la capa Gold, crea las tablas dimensionales y codifica las definiciones de métricas de negocio estandarizadas |
| 5 | Analista de datos | Construye los informes y paneles interactivos en Power BI para mostrar margen, ventas y roturas de stock a la dirección |
| 6 | Científico de datos | Entrena y valida el modelo de Machine Learning para predecir la demanda de productos frescos y evitar la merma |
| 7 | Ingeniero de IA | Integra el modelo de lenguaje en Azure AI Foundry con las APIs de pedidos online para construir el asistente de atención al cliente |

### Tarea 6 — Métricas

**Rotura de stock:** un evento de rotura de stock ocurre cuando el inventario físico disponible de un producto en el sistema de una tienda es igual a cero durante el horario comercial.

**Dos pruebas de calidad (Data Quality) en la tabla Gold:**

1. **Prueba de unicidad e integridad de clave primaria:** validar que la combinación `id_ticket + id_linea_ticket` sea única y no contenga valores nulos.
2. **Prueba de consistencia y rangos lógicos:** verificar que no existan valores donde `importe_venta_neto < 0` ni ventas registradas con `id_producto` o `id_tienda` que no existan.

### Tarea 7 — Ciencia de datos

**Tablas y variables requeridas para el modelo:**

- **Histórico de ventas (`Fact_Ventas`):** variable objetivo (`unidades_vendidas` por producto fresco, tienda y día).
- **Mermas e inventario (`Fact_Mermas` / `Fact_Inventario`):** unidades desechadas por caducidad y stock inicial diario.
- **Meteorología y calendario (`Dim_Tiempo` / `API_Clima`):** temperatura media, precipitación, indicador de día festivo o víspera de festivo.
- **Promociones (`Dim_Producto` / `Fact_Promociones`):** precio de venta y porcentaje de descuento aplicado.

**Cómo escribir las predicciones de vuelta en la plataforma:** el modelo de ML ejecutado en Databricks debe escribir sus resultados diarios directamente en una tabla dedicada en la capa Gold llamada `Gold_Predicciones_Demanda_Frescos`.

### Tarea 8 — Gobierno de datos y privacidad

**Tratamiento de datos de socios (nombre, teléfono, correo):**

- **Capa Bronze:** se almacenan en bruto con acceso estrictamente restringido.
- **Capa Silver:** se aplican algoritmos de enmascaramiento y hashing.
- **Capa Gold:** solo se expone una clave subrogada (`id_socio_hash`). Ningún analista de negocio tiene acceso a datos personales directos.

### Tarea 9 — IA

**Datos necesarios para el asistente en Azure AI Foundry:**

- **Vista de pedidos en tiempo real:** `id_pedido`, `id_cliente`, `estado_pedido` (En preparación, En tránsito, Entregado), `fecha_estimada_entrega`, `empresa_transporte` y `numero_seguimiento`.
- **Base de conocimiento (RAG):** documento de políticas de devoluciones, tiempos de envío y preguntas frecuentes.

**Requisitos de calidad exigidos por el ingeniero de datos:**

- **Frescura de datos (freshness):** la consulta del estado del pedido debe reflejar cambios con una latencia inferior a 5 segundos respecto a la base de datos operativa.
- **Seguridad y aislamiento:** el asistente solo puede responder sobre pedidos asociados al token de sesión del usuario autenticado.
- **Tiempo de respuesta (latencia):** el tiempo total de respuesta de la API del asistente no debe superar los 1,5 segundos por consulta.

---

## Sección 12: Repaso de conceptos

> En el PDF original las opciones correctas están subrayadas; aquí se listan las opciones tal cual, sin marcar la respuesta.

1. Un fichero donde cada evento puede tener campos distintos y anidados es un ejemplo de dato:
   - a) Estructurado
   - b) Semiestructurado
   - c) No estructurado
   - d) Binario

2. ¿Qué formato almacena juntos los valores de cada columna y es el estándar de facto de los lakehouses?
   - a) Avro
   - b) CSV
   - c) Parquet
   - d) XML

3. ¿Qué aporta Delta Lake sobre Parquet?
   - a) Legibilidad humana
   - b) Un registro de transacciones con ACID y versionado
   - c) Almacenamiento orientado a filas
   - d) Soporte exclusivo para imágenes

4. Si una transacción crea un pedido pero falla la reserva de stock y se deshace todo, se está garantizando la:
   - a) Durabilidad
   - b) Atomicidad
   - c) Consistencia
   - d) Disponibilidad

5. En el patrón ELT, las transformaciones se realizan:
   - a) Antes de extraer
   - b) En un servidor intermedio
   - c) En el sistema de destino
   - d) En la aplicación de origen

6. ¿Qué capa de la arquitectura medallón contiene datos limpios, deduplicados y con tipos estandarizados?
   - a) Bronze
   - b) Silver
   - c) Gold
   - d) Platinum

7. ¿Qué rol es el responsable de monitorizar que los pipelines de carga se ejecutan correctamente?
   - a) DBA
   - b) Analista de datos
   - c) Ingeniero de datos
   - d) Ingeniero de IA

8. ¿Qué característica de Azure Storage permite usarlo como data lake?
   - a) File shares
   - b) Tables
   - c) Espacio de nombres jerárquico sobre Blob
   - d) Colas

9. ¿Cuál es la opción recomendada de orquestación cuando todo el trabajo de datos se realiza dentro de Microsoft Fabric?
   - a) Azure Data Factory
   - b) Fabric Data Factory
   - c) Azure Stream Analytics
   - d) Azure Data Explorer

10. ¿Qué servicio usarías para trazar el linaje de un dato desde el TPV hasta un informe de Power BI?
    - a) Microsoft Foundry
    - b) Azure Cosmos DB
    - c) Microsoft Purview
    - d) Azure Databricks

11. Microsoft Fabric se ofrece como:
    - a) IaaS
    - b) PaaS
    - c) SaaS
    - d) On-premises

12. Una empresa necesita detectar en tiempo real cámaras frigoríficas que superan un umbral de temperatura. ¿Qué servicio encaja mejor?
    - a) Power BI
    - b) Azure Stream Analytics
    - c) Azure SQL Managed Instance
    - d) Microsoft Purview

13. ¿Qué rol es responsable de que la métrica "venta neta" tenga una única definición oficial, probada y documentada?
    - a) DBA
    - b) Analytics engineer
    - c) Ingeniero de IA
    - d) Científico de datos

14. ¿Qué rol construiría un modelo para predecir qué clientes dejarán de comprar en los próximos meses?
    - a) Analista de datos
    - b) Arquitecto de datos
    - c) Científico de datos
    - d) DBA

15. ¿Qué rol decide si la plataforma de la empresa se organiza por dominios y qué servicios se usan en cada capa?
    - a) Arquitecto de datos
    - b) Analytics engineer
    - c) Analista de datos
    - d) Ingeniero de IA
