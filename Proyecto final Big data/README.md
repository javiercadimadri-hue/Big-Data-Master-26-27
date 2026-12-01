# Proyecto final Big Data – Arquitectura Medallion Polyglot en Microsoft Fabric + Power BI

Alumno: Javier Abadía Alfaro · Empresa del caso: Iberian Cloud Logistics & E-Commerce S.L.

## Entregables
| Entregable | Ruta |
|---|---|
| Informe Ejecutivo (PDF) | `informe/Informe_Ejecutivo_Iberian_Logistics.pdf` |
| Notebook ejecutado en Fabric | `notebooks/ejecutado/Caso_Practico_Medallion_Polyglot_Fabric_EJECUTADO.ipynb` (+ `.html`) |
| Dashboard Power BI (3 páginas) | `powerbi/Dashboard_Iberian_Logistics.pbix` |

## Estructura
- `enunciado/` – notebook original del caso.
- `notebooks/` – notebook resuelto (fuente importada en Fabric) y `ejecutado/` con las salidas.
- `capturas/` – capturas de Fabric, Spark UI (driver + 2 executors) y de las 3 páginas de Power BI.
- `datos/landing_json/` – los 2 JSON de origen (misma semilla y código que en Fabric, son idénticos).
- `datos/gold_csv/` – export CSV de las 3 tablas Gold y de la auditoría de calidad, descargados del Lakehouse.
- `powerbi/` – `.pbix` descargado del servicio (conexión en directo al modelo semántico `Iberian_Logistics_Gold`).
- `informe/` – Informe Ejecutivo en HTML y PDF.
- `scripts/` – `build_notebook.py` (genera el notebook) y `build_informe.py` (genera el PDF con Chrome headless).

## Recursos en Fabric (área de trabajo "Proyecto Final Big Data - Iberian Logistics", capacidad de prueba)
- Lakehouse `iberian_logistics_db` (sin esquemas) con tablas Bronze, Silver, Gold y `audit_bronze_quality`.
- Notebook `Caso_Practico_Medallion_Polyglot_Fabric` (Spark Runtime 1.3 / Spark 3.5).
- Modelo semántico Direct Lake `Iberian_Logistics_Gold` (12 medidas DAX) e informe `Dashboard_Iberian_Logistics`.

## Nota técnica
El intérprete Scala de Fabric necesita `OuterScopes.addOuterScope(this)` en la misma línea que cada `case class` para que funcionen los encoders de `Dataset[T]` (ver sección 2 del informe).

## Despliegue a producción (nota extra)
Según indicó el profesor, en Fabric se considera producción el **flujo en streaming** junto con la **publicación en una Fabric App**:
- `notebooks/Streaming_Tiempo_Real_Fabric.ipynb` (ejecutado en `notebooks/ejecutado/Streaming_Tiempo_Real_Fabric_EJECUTADO.*`): un generador de pedidos en tiempo real alimenta un pipeline de Spark Structured Streaming que escribe en Bronze, Silver y Gold (`stream_bronze_orders`, `stream_silver_orders`, `stream_gold_sales_minute`, `stream_gold_sla_carrier`).
- Modelo semántico `Iberian_Logistics_Gold`: incluye las tablas de streaming y las medidas `Pedidos RT`, `Facturacion RT` y `SLA RT %`. El informe tiene una página nueva, "4. Tiempo real (Streaming)".
- Fabric App **Iberian Logistics - Analytics**: publicada con las 4 páginas para toda la organización (Tajamar). Enlace: https://app.fabric.microsoft.com/Redirect?action=OpenApp&appId=4bd293e7-2d71-4f31-8933-f8d54e1d2aa4&ctid=68519e48-83f3-435f-a38a-1a7aa77ba987&experience=fabric-developer
- Capturas en `capturas/produccion/`. El proceso está explicado en la sección 9 del Informe Ejecutivo.
- `scripts/build_streaming_notebook.py` genera el notebook de streaming.
