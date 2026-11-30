# 🦆 Práctica Guiada: Análisis de Datos de Alto Rendimiento con DuckDB

Este repositorio contiene el material y la guía paso a paso para la sesión práctica de introducción a **DuckDB**, orientada a entornos de **Inteligencia Artificial y Big Data**. 

El objetivo de la práctica es recorrer el ciclo de vida completo de un dataset analítico: desde la ingesta rápida de datos crudos en formato CSV mediante Python, hasta su exploración estadística avanzada en una interfaz gráfica (DBeaver) y su optimización final al formato columnar **Parquet**.

---

## 🛠️ Requisitos Previos

Antes de iniciar la ejecución del proyecto, asegúrate de contar con el siguiente entorno configurado en tu equipo:

1. **Python 3.8+** instalado y accesible desde la terminal.
2. **Visual Studio Code (VS Code)** con la extensión oficial de Python.
3. **DBeaver Community Edition** (cliente universal de bases de datos).
4. El dataset original **`diamonds.csv`** descargado en la carpeta raíz de tu proyecto.

---

## 🚀 Estructura de la Práctica

### Fase 1: Ingesta y Creación de la Base de Datos (Python)
En esta etapa utilizaremos la librería nativa de DuckDB para ingerir el archivo CSV e inferir automáticamente los tipos de datos, generando un archivo de base de datos local y portátil (`diamantes_db.duckdb`).

1. Instala la dependencia principal:
   ```bash
   pip install duckdb
   ```
2. Ejecuta el script de creación (`crear_db.py`) para volcar los datos crudos en una tabla analítica persistente.

### Fase 2: Conexión y Validación (DBeaver)
Una vez generada la base de datos local, nos conectaremos a ella desde DBeaver (descargando el driver JDBC oficial de DuckDB al crear la conexión) para validar la integridad de la ingesta mediante consultas SQL estándar:
* Inspección de esquema y tipos de datos (`DESCRIBE diamantes;`).
* Verificación de volumen de registros (`SELECT COUNT(*) FROM diamantes;`).

### Fase 3: Análisis Exploratorio de Datos (EDA) con SQL
Aprovecharemos el motor vectorizado y las funcionalidades analíticas nativas de DuckDB para extraer métricas clave del dataset sin necesidad de cargar los datos en memoria con librerías externas:
* **Resumen estadístico instantáneo:** Uso del comando nativo `SUMMARIZE` para obtener medias, desviaciones estándar, cuartiles y conteo de nulos en una sola instrucción.
* **Agregaciones y segmentación:** Cálculo de precios medios, quilates y rentabilidad agrupados por calidad de corte (`cut`) y claridad (`clarity`).

### Fase 4: Optimización y Exportación a Parquet
Finalmente, transformaremos los datos procesados en un formato optimizado para almacenamiento en Data Lakes y entrenamiento de modelos de Machine Learning:
* Exportación directa de la tabla a formato columnar comprimido mediante la sentencia `COPY TO ... (FORMAT PARQUET)`.
* **Consultas Zero-Copy (Sin ingesta):** Demostración de lectura directa sobre el archivo `.parquet` recién generado sin necesidad de importarlo a ninguna base de datos.


