#  Big Data — Master 25-26

Repositorio donde voy subiendo las prácticas, laboratorios y proyectos del Máster en Inteligencia Artificial y Big Data que estoy cursando en **Tajamar**.

Aquí se recoge todo lo que voy aprendiendo durante el curso: desde bases de datos y SQL hasta Python, PySpark, Azure Databricks, Microsoft Fabric y visualización de datos, con la mirada puesta en la **Ingeniería de Datos**.

## Estructura del repositorio

| Carpeta | Contenido |
|---|---|
| [`Practicas/`](./Practicas) | Prácticas de clase (numeradas): Azure, SQL Server, Data Vault, arquitectura Medallion, PySpark, Delta Lake, Power BI... |
| [`DP-750/`](./DP-750) | 14 laboratorios de la certificación Microsoft DP-750 (ingeniería de datos con Azure Databricks) |
| [`DP-800/`](./DP-800) | 9 laboratorios de la certificación Microsoft DP-800 (bases de datos SQL en Azure e IA aplicada a datos) |
| [`Proyecto final Big data/`](./Proyecto%20final%20Big%20data) | Proyecto final: arquitectura Medallion Polyglot en Microsoft Fabric + Power BI + streaming en tiempo real |
| [`python_big_data_engineering/`](./python_big_data_engineering) | Ejercicios de Python: programación orientada a objetos, funcional y modular, y modelo de examen |
| [`Pruebas DuckDB/`](./Pruebas%20DuckDB) | Práctica guiada con DuckDB: de CSV a Parquet con análisis exploratorio en SQL |

## Temas que se trabajan

- **Cloud:** servicios de datos en Microsoft Azure y control de costes
- **Bases de datos:** SQL Server, T-SQL (CTE, vistas, CTAS, procedimientos, triggers), Azure SQL, NoSQL (Cosmos DB)
- **Modelado de datos:** Data Vault, modelo dimensional (dimensiones y hechos), arquitectura Medallion (Bronze / Silver / Gold)
- **Python:** POO, programación funcional, recursión, programación modular
- **Big Data:** formatos de datos (CSV, JSON, Avro, Parquet, Delta Lake), arquitecturas Lambda y Kappa, PySpark y Structured Streaming
- **Azure Databricks:** cómputo, notebooks, Unity Catalog, Lakeflow Jobs y Delta Lake (time travel, MERGE, OPTIMIZE)
- **Microsoft Fabric:** Lakehouse, notebooks Spark (Python + Scala), modelo semántico Direct Lake, Fabric App
- **IA aplicada a datos:** JSON en SQL, embeddings, búsqueda vectorial y sistema RAG en Azure SQL
- **Machine Learning:** predicción de bajas (*churn*) con regresión logística y GBT
- **Visualización:** dashboards con Power BI y medidas DAX

## Proyectos destacados

- **Proyecto final · Iberian Logistics** ([carpeta](./Proyecto%20final%20Big%20data)): arquitectura Medallion *polyglot* en Microsoft Fabric sobre un caso de logística y e-commerce. Parte de dos JSON de origen y construye Bronze con auditoría de calidad, Silver y tres *data marts* Gold (ventas, SLA logístico y Customer 360 con RFM), con Delta Lake (OPTIMIZE e historial). Incluye modelo semántico Direct Lake con 12 medidas DAX, dashboard en Power BI, informe ejecutivo en PDF y una parte de producción: pipeline de **Spark Structured Streaming** en tiempo real publicado en una **Fabric App**.
- **TechVentas** (Práctica 25): ETL completo en Azure Databricks con PySpark, de datos sucios a KPIs en Gold, con Delta Lake avanzado y dashboard en Power BI.
- **NebulaPlay** (Práctica 26): pipeline Medallion y modelo de predicción de *churn* con dashboard en Power BI.
- **Pipeline Medallion en SQL Server** (Práctica 12): Bronze, Silver y Gold con scripts de carga, checks de calidad y tests.

## Cómo está organizado cada trabajo

Cada práctica o laboratorio tiene su propia carpeta, que suele incluir:

- la memoria o guía en Word / Markdown / PDF,
- el código (scripts `.sql`, `.py` o notebooks `.ipynb`),
- capturas de pantalla de los resultados.

Algunas carpetas tienen además su propio `README.md` con más detalle.

## Herramientas utilizadas

Azure · Microsoft Fabric · SQL Server · Python · PySpark · Scala · Databricks · DuckDB · DBeaver · Power BI · VS Code · Git y GitHub
