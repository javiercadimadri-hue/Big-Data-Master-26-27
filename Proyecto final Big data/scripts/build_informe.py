# -*- coding: utf-8 -*-
"""Genera informe/Informe_Ejecutivo.html y lo convierte a PDF con Chrome headless."""
import os, subprocess, base64

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CAP = os.path.join(ROOT, "capturas")
OUT_HTML = os.path.join(ROOT, "informe", "Informe_Ejecutivo.html")
OUT_PDF = os.path.join(ROOT, "informe", "Informe_Ejecutivo_Iberian_Logistics.pdf")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def img(name, caption):
    with open(os.path.join(CAP, name), "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    return f'<figure><img src="data:image/jpeg;base64,{b64}"/><figcaption>{caption}</figcaption></figure>'


def table(headers, rows, cls=""):
    h = "".join(f"<th>{x}</th>" for x in headers)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


html = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<title>Informe Ejecutivo - Iberian Cloud Logistics</title>
<style>
@page {{ size: A4; margin: 16mm 15mm 16mm 15mm; }}
body {{ font-family: "Segoe UI", Arial, sans-serif; font-size: 10.5pt; color: #1f2933; line-height: 1.45; }}
h1 {{ font-size: 22pt; margin: 0 0 4px 0; color: #0b3d5c; }}
h2 {{ font-size: 14pt; color: #0b3d5c; border-bottom: 2px solid #0b3d5c; padding-bottom: 3px; margin-top: 22px; }}
h3 {{ font-size: 11.5pt; color: #0b3d5c; margin: 14px 0 6px 0; }}
.cover {{ height: 250mm; display: flex; flex-direction: column; justify-content: center; page-break-after: always; }}
.cover .sub {{ font-size: 13pt; color: #52606d; margin-bottom: 30px; }}
.cover table td {{ border: none; padding: 3px 10px 3px 0; font-size: 11pt; }}
table {{ border-collapse: collapse; width: 100%; margin: 6px 0 10px 0; font-size: 9.5pt; }}
th, td {{ border: 1px solid #cbd2d9; padding: 4px 6px; text-align: left; }}
th {{ background: #e4ecf2; }}
figure {{ margin: 10px 0 14px 0; page-break-inside: avoid; }}
figure img {{ width: 100%; border: 1px solid #cbd2d9; }}
figcaption {{ font-size: 8.5pt; color: #52606d; margin-top: 3px; }}
.kpi {{ display: flex; gap: 8px; margin: 8px 0; }}
.kpi div {{ flex: 1; background: #f0f4f8; border-left: 4px solid #0b3d5c; padding: 6px 8px; }}
.kpi b {{ display: block; font-size: 14pt; color: #0b3d5c; }}
.box {{ background: #f7f9fb; border: 1px solid #d9e2ec; padding: 8px 10px; margin: 8px 0; }}
.pb {{ page-break-before: always; }}
code {{ background: #eef2f6; padding: 0 3px; font-size: 9pt; }}
</style></head><body>

<div class="cover">
  <h1>Informe Ejecutivo</h1>
  <div class="sub">Arquitectura Medallion Polyglot (PySpark + Scala Datasets) sobre Microsoft Fabric y Power BI</div>
  <table>
    <tr><td><b>Empresa</b></td><td>Iberian Cloud Logistics &amp; E-Commerce S.L.</td></tr>
    <tr><td><b>Alumno</b></td><td>Javier Abadía Alfaro</td></tr>
    <tr><td><b>Entorno</b></td><td>Microsoft Fabric (prueba) · Spark Runtime 1.3 (Spark 3.5.5, Delta Lake 3.2) · Lakehouse <code>iberian_logistics_db</code> · Power BI</td></tr>
    <tr><td><b>Fecha</b></td><td>28 de noviembre de 2026</td></tr>
    <tr><td><b>Entregables</b></td><td>Notebook ejecutado (.ipynb y .html), <code>Dashboard_Iberian_Logistics.pbix</code> y este informe</td></tr>
  </table>
</div>

<h2>1. Resumen ejecutivo</h2>
<p>Se ha construido un pipeline de datos extremo a extremo con arquitectura <b>Medallion (Bronze → Silver → Gold)</b> sobre tablas <b>Delta Lake</b> en un Lakehouse de Microsoft Fabric. La ingesta y los datamarts se programan en <b>PySpark</b>, y la limpieza de la capa Silver se hace en <b>Scala con <code>Dataset[T]</code> fuertemente tipados</b>. Las tres tablas Gold alimentan un <b>dashboard de Power BI de tres páginas</b>.</p>
<div class="kpi">
  <div>Facturación (sin cancelados)<b>637.387 €</b></div>
  <div>Pedidos válidos en Silver<b>609</b></div>
  <div>Clientes válidos<b>134</b></div>
  <div>SLA On-Time global<b>61,4 %</b></div>
</div>
<ul>
  <li><b>Calidad de datos:</b> se descarta el <b>28,6 %</b> de los registros de pedidos (244 de 853) y el <b>19,8 %</b> de los de clientes (33 de 167) por duplicados, claves nulas, valores fuera de rango e integridad referencial.</li>
  <li><b>Ventas:</b> la combinación ciudad + categoría que más factura es <b>Bilbao · Moda</b> (33.259 €), y Bilbao aparece 3 veces en el Top 5.</li>
  <li><b>Logística:</b> <b>TransNorte</b> es el operador con peor puntualidad en envíos entregados (<b>57,3 %</b> On-Time) y el mayor retraso medio (<b>0,93 días</b>).</li>
  <li><b>Clientes:</b> 17 clientes <b>Champion</b> concentran el 25,9 % del LTV. 35 clientes están <b>At Risk / Churn</b> (más de 90 días sin comprar) y representan 107.495 € (16,9 %) de LTV que conviene recuperar.</li>
  <li><b>Producción:</b> el pipeline se ha desplegado con un <b>flujo en streaming en tiempo real</b> (Spark Structured Streaming: Bronze → Silver → Gold) y los resultados se publican en la <b>Fabric App "Iberian Logistics - Analytics"</b>, que incluye una página de KPIs en tiempo real (sección 9).</li>
</ul>

<h2>2. Adaptación del entorno: de Azure Databricks a Microsoft Fabric</h2>
<p>El enunciado está pensado para Azure Databricks. El proyecto se ha hecho en Microsoft Fabric con estas equivalencias:</p>
{table(["Enunciado (Databricks)", "Implementación en Fabric"], [
 ["Clúster multi-node 1 Driver + 2 Workers", "Starter Pool del workspace (nodos Medium de 8 vCores / 56 GB) con asignación dinámica de executors. La Spark UI muestra el driver y 2 executors."],
 ["Runtime 14.3/15.4 LTS (Spark 3.5)", "Fabric Runtime 1.3 (Spark 3.5.5 + Delta Lake 3.2). El 2.0 (Spark 4.1) se descartó para ceñirse al enunciado."],
 ["hive_metastore + base de datos iberian_logistics_db", "Lakehouse llamado <code>iberian_logistics_db</code> (sin esquemas), adjuntado como Lakehouse por defecto"],
 ["DBFS dbfs:/tmp/... y dbutils.fs", "OneLake <code>Files/iberian_logistics_polyglot/...</code> y <code>notebookutils.fs</code>"],
 ["%python / %scala / %sql", "%%pyspark (por defecto) / %%spark / %%sql"],
 ["Tablas Delta con option('path')", "Tablas Delta gestionadas en <code>Tables/</code> y copia Delta en <code>Files/.../bronze|silver</code>"],
 ["Conector Databricks en Power BI", "Modelo semántico Direct Lake <code>Iberian_Logistics_Gold</code> e informe de Power BI descargado como .pbix"],
])}
<div class="box"><b>Incidencia resuelta (Scala en Fabric):</b> el intérprete Scala de Fabric genera las clases de cada celda en paquetes <code>$default$lineNN.$read$$iw...</code> que Spark no reconoce como REPL. Por eso falla <i>"Unable to generate an encoder for inner class"</i> al usar <code>.as[CustomerRaw]</code>. La solución es registrar el ámbito externo en la misma línea que define cada case class: <code>) ; OuterScopes.addOuterScope(this)</code>. Con eso los <code>Dataset[T]</code> tipados funcionan sin cambiar la lógica del enunciado.</div>

<h2>3. Evidencia 1: clúster y paralelismo (Spark UI)</h2>
<p><code>sc.defaultParallelism</code> devolvió <b>8</b>: es el número total de cores disponibles en los executors en el momento de la ejecución. Cada executor del Starter Pool tiene 8 cores y 56 GB, y la asignación dinámica (min 1 / max 199) añade o quita executors según la carga. En la pestaña <b>Executors</b> se ven el <b>driver</b> y <b>2 executors</b>: el executor 1 hizo la primera parte del trabajo (1.322 tareas) y se liberó por inactividad, y el executor 2 hizo el resto (3.060 tareas). Es el equivalente en Fabric al clúster 1 Driver + 2 Workers del enunciado. Las 8 particiones de prueba (10.000 registros) se repartieron a 1.250 registros por partición.</p>
{img("02_spark_ui_executors.jpg", "Spark UI · pestaña Executors: driver + 2 executors (8 cores y 33,4 GiB de memoria de almacenamiento cada uno), 4.382 tareas completadas y 0 fallidas.")}
{img("01_paso02_paralelismo.jpg", "PASO 0.2 · configuración del clúster: paralelismo por defecto 8, 200 particiones de shuffle, Spark 3.5.5, asignación dinámica activa.")}
{img("03_spark_ui_jobs.jpg", "Spark UI · pestaña Jobs: 414 jobs completados en la ejecución completa del notebook.")}

<h2 class="pb">4. Capa Bronze: ingesta y auditoría de calidad</h2>
<p>Se generan los dos JSON sucios (167 clientes y 853 pedidos) en <code>Files/.../landing_json</code>. Se leen con PySpark, se añaden <code>_ingestion_timestamp</code> y <code>_source_file</code> (<code>_metadata.file_path</code>), se reparticionan en 4 y se guardan como tablas Delta <code>bronze_customers</code> y <code>bronze_orders_shipments</code>.</p>
{img("05_ej1_bronze.jpg", "Ejercicio 1 · ingesta Bronze: 167 y 853 filas, 4 particiones y esquema con columnas de auditoría.")}
<h3>Tabla comparativa de calidad (Bronze)</h3>
{table(["Tabla", "Chequeo", "Filas afectadas"], [
 ["bronze_customers", "Total de filas", "167"],
 ["bronze_customers", "customer_id nulo / vacío", "5"],
 ["bronze_customers", "Edad fuera de [18, 100]", "18"],
 ["bronze_customers", "Email sin '@'", "12"],
 ["bronze_customers", "Segmento nulo (y 6 variantes sucias de texto)", "19"],
 ["bronze_customers", "Duplicados sobre customer_id no nulo", "12"],
 ["bronze_orders_shipments", "Total de filas", "853"],
 ["bronze_orders_shipments", "customer_id nulo", "52"],
 ["bronze_orders_shipments", "quantity &lt;= 0", "53"],
 ["bronze_orders_shipments", "unit_price &lt;= 0", "42"],
 ["bronze_orders_shipments", "actual_delivery_days nulo (se imputa)", "26"],
 ["bronze_orders_shipments", "Duplicados sobre order_id", "53"],
 ["bronze_orders_shipments", "Pedidos de clientes inexistentes", "52"],
 ["bronze_orders_shipments", "delivery_status sucio ('delivered ')", "171"],
])}
{img("06_ej2_auditoria_bronze.jpg", "Ejercicio 2 · auditoría de calidad en Bronze (también se guarda en la tabla audit_bronze_quality).")}

<h2 class="pb">5. Capa Silver: limpieza tipada en Scala</h2>
<p>Las reglas están en <code>object SilverRules extends Serializable</code> para que se puedan enviar a los executors sin errores <i>Task not serializable</i>:</p>
<ul>
 <li><b>Clientes:</b> <code>customer_id</code> no nulo ni vacío y edad en [18, 100]. <code>segment</code> se normaliza (trim, mayúsculas, sin tildes) a VIP / BASICO / ESTANDAR (los nulos pasan a ESTANDAR). Un email sin '@' se guarda como nulo (el cliente sigue siendo válido pero no se puede contactar).</li>
 <li><b>Pedidos:</b> IDs no nulos, <code>quantity &gt; 0</code>, <code>unit_price &gt; 0</code>. <code>actual_delivery_days</code> nulo se imputa con el prometido y <code>delivery_status</code> se normaliza. Se calculan <code>gross_amount</code>, <code>total_order_value</code>, <code>delay_days</code> e <code>is_on_time</code>.</li>
 <li><b>Encadenado:</b> <code>.filter</code> → <code>.dropDuplicates</code> → <code>.map</code>, y la integridad referencial se valida con <code>joinWith</code> (inner) contra <code>silver_customers</code>.</li>
</ul>
{table(["Entidad", "Bronze", "Tras reglas + deduplicación", "Tras integridad referencial (Silver)", "% descartado"], [
 ["Pedidos", "853", "726", "609", "28,6 %"],
 ["Clientes", "167", "134", "134", "19,8 %"],
])}
<p>En clientes, las 33 filas descartadas son 12 duplicados, 5 claves nulas y 16 edades inválidas. En pedidos, 53 son duplicados, 74 no cumplen las reglas de negocio y 117 apuntan a clientes que no existen o no son válidos en Silver.</p>
{img("07_ej3_silver_scala.jpg", "Ejercicio 3 · resultado de la celda Scala: 134 clientes y 609 pedidos válidos con segmentos y estados ya normalizados.")}

<h2 class="pb">6. Capa Gold: datamarts</h2>
{table(["Datamart", "Grano", "Métricas", "Filas"], [
 ["gold_dm_sales_performance", "year_month × city × segment × product_category (sin CANCELLED)", "total_orders, total_units_sold, total_gross_revenue, total_billed_amount, avg_order_ticket", "361"],
 ["gold_dm_logistics_sla", "carrier × city × delivery_status", "total_shipments, avg_promised_days, avg_actual_days, avg_delay_days, sla_on_time_pct, avg_shipping_cost", "110"],
 ["gold_dm_customer_360_rfm", "Cliente (sin CANCELLED)", "frequency_orders, monetary_ltv, avg_ticket, last_order_date, recency_days, customer_on_time_experience_pct, rfm_tier", "129"],
])}
<p><b>Segmentación RFM:</b> la fecha de referencia es el último pedido del dataset (08/10/2026), para que el resultado sea reproducible. Los umbrales salen de los propios datos (frecuencia P50 = 3 y P75 = 5; LTV P50 = 4.010 € y P75 = 7.413 €):</p>
<ul>
 <li><b>At Risk / Churn:</b> más de 90 días sin comprar.</li>
 <li><b>Champion:</b> 45 días o menos desde la última compra, y frecuencia y LTV en el cuartil superior (P75).</li>
 <li><b>Loyal High-Value:</b> frecuencia y LTV por encima de la mediana.</li>
 <li><b>Regular:</b> el resto.</li>
</ul>
{img("08_ej4_gold_datamarts.jpg", "Ejercicio 4 · construcción de los datamarts Gold, umbrales RFM y reparto por rfm_tier.")}
{img("12_lakehouse_tablas_gold_rfm.jpg", "Lakehouse iberian_logistics_db: tablas Bronze, Silver y Gold, con vista previa de gold_dm_customer_360_rfm.")}

<h2 class="pb">7. Respuestas a las 4 preguntas del comité de dirección</h2>
<h3>Pregunta 1 · Top 5 Ciudad + Categoría por facturación y ticket medio</h3>
{table(["Ciudad", "Categoría", "Facturación (€)", "Pedidos", "Ticket medio (€)"], [
 ["Bilbao", "Moda", "33.259,08", "22", "1.511,78"],
 ["Zaragoza", "Electrónica", "33.002,19", "18", "1.833,46"],
 ["Barcelona", "Electrónica", "32.312,99", "17", "1.900,76"],
 ["Bilbao", "Alimentación", "31.508,37", "19", "1.658,34"],
 ["Bilbao", "Deportes", "27.769,53", "20", "1.388,48"],
])}
<p>Bilbao es la plaza más rentable (3 de las 5 combinaciones). Electrónica tiene los tickets más altos (más de 1.800 €).</p>
<h3>Pregunta 2 · Operador con peor % SLA On-Time en envíos DELIVERED</h3>
{table(["Operador", "Envíos DELIVERED", "SLA On-Time %", "Retraso medio (días)"], [
 ["<b>TransNorte</b>", "82", "<b>57,32 %</b>", "<b>0,93</b>"],
 ["RápidoSur", "62", "62,90 %", "0,39"],
 ["EcoLogix", "56", "64,29 %", "0,84"],
 ["ExpressIberia", "59", "66,10 %", "0,68"],
])}
<p>TransNorte es el peor operador: el que más envíos entregados mueve y el que menos cumple el plazo. Es el primer candidato para renegociar el SLA o pasar volumen a ExpressIberia.</p>
{img("09_ej5_preguntas_1_2.jpg", "Ejercicio 5 · resultados de las preguntas 1 y 2 en Spark SQL.")}
<h3>Pregunta 3 · Clientes y LTV por rfm_tier</h3>
{table(["rfm_tier", "Clientes", "LTV acumulado (€)", "% del LTV", "Recencia media (días)"], [
 ["Loyal High-Value", "36", "254.706,16", "39,96 %", "44,8"],
 ["Champion", "17", "164.901,13", "25,87 %", "18,7"],
 ["Regular", "41", "110.284,84", "17,30 %", "36,0"],
 ["At Risk / Churn", "35", "107.494,77", "16,86 %", "137,5"],
])}
<h3>Pregunta 4 · % de pedidos de Bronze descartados al pasar a Silver</h3>
<p><b>28,60 %</b> (244 de 853 pedidos). En clientes, el 19,76 % (33 de 167).</p>
{img("10_ej5_preguntas_3_4.jpg", "Ejercicio 5 · resultados de las preguntas 3 y 4.")}
<h3>Optimización Delta</h3>
<p>Antes de conectar Power BI se ejecuta <code>OPTIMIZE ... ZORDER BY</code> sobre las 3 tablas Gold: (year_month, city), (carrier) y (rfm_tier, customer_id). <code>DESCRIBE HISTORY</code> muestra la operación OPTIMIZE con zOrderBy en la versión 1 de la tabla.</p>
{img("11_ej5_optimize_history.jpg", "OPTIMIZE + ZORDER y DESCRIBE HISTORY de gold_dm_sales_performance.")}

<h2>8. Dashboard de Power BI</h2>
<p>Sobre las tres tablas Gold se ha creado el modelo semántico <code>Iberian_Logistics_Gold</code> con 12 medidas DAX (entre ellas <code>Facturacion Total</code>, <code>Ticket Medio</code>, <code>SLA On-Time %</code> ponderado por envíos, <code>Retraso Medio (dias)</code>, <code>Clientes</code> y <code>LTV Total</code>) y el informe <code>Dashboard_Iberian_Logistics</code>, con tres páginas:</p>
<ol>
 <li><b>Comercial / Ventas:</b> KPIs de facturación, pedidos, ticket medio y unidades; facturación por ciudad y por categoría; evolución mensual; filtro por segmento.</li>
 <li><b>Operaciones / SLA logístico:</b> KPIs de envíos, SLA On-Time, retraso y coste medio; SLA y retraso por operador; matriz operador × estado de entrega.</li>
 <li><b>Fidelización / RFM:</b> KPIs de clientes, LTV, recencia y experiencia On-Time; clientes y LTV por <code>rfm_tier</code>; ranking de clientes por LTV.</li>
</ol>
<p>Tras el despliegue a producción se ha añadido una cuarta página, <b>4. Tiempo real (Streaming)</b>, que se describe en la sección 9.</p>
<div class="box"><b>Fichero del dashboard:</b> <code>Proyecto final Big data\powerbi\Dashboard_Iberian_Logistics.pbix</code></div>

<h2 class="pb">9. Despliegue a producción: streaming en tiempo real y Fabric App</h2>
<p>Según la indicación del profesor, en Fabric "llevar a producción" significa dos cosas: <b>(1)</b> que los datos se generen y procesen <b>en tiempo real con streaming</b> y <b>(2)</b> que los resultados se publiquen en una <b>Fabric App</b>. Antes de empezar se comprobó que la suscripción lo permite: el área de trabajo, con la capacidad de prueba de Fabric, muestra la opción <i>Crear aplicación</i> habilitada.</p>
<h3>Arquitectura del despliegue</h3>
{table(["Pieza", "Elemento de Fabric", "Qué hace"], [
 ["Fuente en tiempo real", "Notebook <code>Streaming_Tiempo_Real_Fabric</code>: generador en un hilo en segundo plano", "Cada 10 s deja en <code>Files/iberian_logistics_polyglot/streaming/landing_orders</code> un JSON con 15-40 pedidos nuevos, con la misma suciedad que el caso (duplicados, cantidades y precios negativos, clientes nulos o inexistentes, estados sin normalizar)"],
 ["Bronze streaming", "Spark Structured Streaming → Delta <code>stream_bronze_orders</code>", "<code>readStream</code> de JSON con esquema fijo, columnas de auditoría, <i>trigger</i> de 10 s y <i>checkpoint</i> en OneLake"],
 ["Silver streaming", "Structured Streaming → Delta <code>stream_silver_orders</code>", "Reglas de calidad de la capa Silver, deduplicación con <i>watermark</i> de 10 min, imputación, métricas de SLA e integridad referencial con un <i>stream-static join</i> contra <code>silver_customers</code>"],
 ["Gold streaming", "<code>foreachBatch</code> → <code>stream_gold_sales_minute</code> y <code>stream_gold_sla_carrier</code>", "En cada micro-batch (cada 20 s) se recalculan la facturación por minuto, ciudad y categoría, y el SLA en tiempo real por operador"],
 ["Consumo", "Modelo semántico Direct Lake <code>Iberian_Logistics_Gold</code> + página 4 del informe", "Las tablas de streaming se añaden al modelo con las medidas <code>Pedidos RT</code>, <code>Facturacion RT</code> y <code>SLA RT %</code>. Al ser Direct Lake, el informe lee la última versión Delta sin necesidad de importar"],
 ["Publicación", "Fabric App <code>Iberian Logistics - Analytics</code>", "App publicada con las 4 páginas del dashboard para toda la organización"],
])}
{img("produccion/P01_workspace_produccion.jpg", "Área de trabajo en producción: Lakehouse, notebooks batch y de streaming, modelo semántico e informe incluido en la aplicación.")}
{img("produccion/P01b_notebook_streaming_codigo.jpg", "Notebook de streaming en Fabric: query Bronze (readStream → Delta) y capa Silver en streaming con watermark, deduplicación y join de integridad.")}

<h3 class="pb">Ejecución del flujo en tiempo real</h3>
<p>Se ejecutó el flujo durante unos 5 minutos (30 ficheros, uno cada 10 s). En la Spark UI aparecen las <b>3 queries de Structured Streaming</b> activas a la vez, y el notebook muestra cada 30 s cómo crecen Bronze, Silver y Gold mientras llegan datos nuevos:</p>
{table(["Momento", "Registros generados", "Bronze", "Silver", "Filas Gold (minuto × ciudad × categoría)"], [
 ["+0 s", "56", "56", "0", "0"],
 ["+85 s", "306", "269", "194", "53"],
 ["+190 s", "655", "619", "484", "108"],
 ["+295 s (final)", "914", "914", "721 → 756", "167"],
])}
<p><b>Resultado:</b> se generaron 914 pedidos en tiempo real. Los 914 llegaron a Bronze y 756 pasaron a Silver, así que el flujo descartó el 17,29 %: duplicados, valores inválidos y clientes inexistentes, igual que la capa batch. El SLA en tiempo real vuelve a señalar a <b>TransNorte</b> como el operador menos puntual (53,9 % On-Time y 1,16 días de retraso medio), lo que confirma lo que se vio en el análisis histórico.</p>
{img("produccion/P02_spark_ui_streaming_queries.jpg", "Spark UI · Structured Streaming: las queries bronze_orders_stream, silver_orders_stream y gold_realtime_stream en estado RUNNING.")}
{img("produccion/P03_spark_ui_silver_stream_stats.jpg", "Estadísticas de la query Silver: tasa de entrada y de proceso (registros/s), filas por micro-batch y duración de cada batch.")}
{img("produccion/P04_streaming_monitor_tiempo_real.jpg", "Monitorización en el notebook: las tablas Bronze, Silver y Gold crecen en cada lectura mientras el generador emite pedidos.")}
{img("produccion/P05_streaming_resumen.jpg", "Resumen del flujo: 914 registros generados, 914 en Bronze, 756 en Silver y 158 descartados (17,29 %).")}
{img("produccion/P06_streaming_gold_tablas.jpg", "Tablas Gold en streaming: SLA en tiempo real por operador y facturación por minuto. Al final de la demo las queries se paran de forma controlada para no consumir capacidad.")}

<h3 class="pb">Publicación en Fabric App</h3>
<p>La app <b>Iberian Logistics - Analytics</b> se creó desde el área de trabajo (<i>Crear aplicación</i>) en tres pasos:</p>
<ol>
 <li><b>Configuración:</b> nombre, descripción y tema.</li>
 <li><b>Contenido:</b> el informe <code>Dashboard_Iberian_Logistics</code> con sus 4 páginas.</li>
 <li><b>Audiencia:</b> toda la organización.</li>
</ol>
<p>Una vez publicada, se accede a ella desde <i>Aplicaciones</i> o con el enlace que genera Fabric. La audiencia es <b>toda la organización</b>: cualquier usuario del inquilino de Tajamar (incluido el profesor) la abre con su cuenta, sin tener que añadirlo a mano.</p>
<div class="box"><b>Acceso a la Fabric App "Iberian Logistics - Analytics":</b><br/><a href="https://app.fabric.microsoft.com/Redirect?action=OpenApp&appId=4bd293e7-2d71-4f31-8933-f8d54e1d2aa4&ctid=68519e48-83f3-435f-a38a-1a7aa77ba987&experience=fabric-developer">https://app.fabric.microsoft.com/Redirect?action=OpenApp&appId=4bd293e7-2d71-4f31-8933-f8d54e1d2aa4&ctid=68519e48-83f3-435f-a38a-1a7aa77ba987&experience=fabric-developer</a><br/><span style="font-size:9pt;color:#52606d">Requiere iniciar sesión con una cuenta de la organización (Tajamar).</span></div>
{img("produccion/P07_app_configuracion.jpg", "Paso 1 · configuración de la aplicación.")}
{img("produccion/P09_app_pag4_tiempo_real.jpg", "Paso 2 · contenido: el informe con sus 4 páginas, incluida la nueva página de tiempo real.")}
{img("produccion/P10_app_publicada.jpg", "Paso 3 · publicación correcta de la aplicación, con su enlace de acceso.")}
{img("produccion/P11_app_tiempo_real_consumo.jpg", "La app publicada, vista como consumidor: página 4 con los KPIs en tiempo real (pedidos, facturación y SLA), la facturación por minuto y el SLA por operador.")}
<div class="box"><b>Funcionamiento continuo en producción:</b> para la entrega el flujo se ejecutó como demostración de 5 minutos y después se pararon las queries, porque la capacidad es de prueba. En una operación real basta con quitar la parada final (las queries siguen activas indefinidamente gracias a sus <i>checkpoints</i>) o programar el notebook. El generador se sustituiría por la fuente real de pedidos, por ejemplo un Eventstream o un Event Hub que escriba en la misma landing zone. La app no necesita ningún cambio, porque Direct Lake siempre muestra la última versión de las tablas Delta.</div>
</body></html>"""

with open(OUT_HTML, "w", encoding="utf-8") as f:
    f.write(html)
print("HTML:", OUT_HTML)

subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={OUT_PDF}", "file:///" + OUT_HTML.replace("\\", "/")], check=True)
print("PDF:", OUT_PDF, os.path.getsize(OUT_PDF))
