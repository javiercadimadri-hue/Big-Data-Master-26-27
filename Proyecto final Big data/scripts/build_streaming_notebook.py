# -*- coding: utf-8 -*-
"""Genera el notebook de streaming (despliegue a producción) para Microsoft Fabric."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "notebooks", "Streaming_Tiempo_Real_Fabric.ipynb")
OUT_CELLS = os.path.join(HERE, "..", "notebooks", "streaming_cells.json")

cells = []
def md(s): cells.append({"cell_type": "markdown", "metadata": {}, "source": s.strip("\n")})
def code(s): cells.append({"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": s.strip("\n")})

md(r"""
# Despliegue a producción · Flujo en streaming en tiempo real (Microsoft Fabric)
**Empresa:** Iberian Cloud Logistics & E-Commerce S.L. · **Alumno:** Javier Abadía Alfaro

Este notebook pone en producción el pipeline Medallion con **datos generados en tiempo real**:

1. Un **generador** (hilo en segundo plano) simula la llegada continua de pedidos: cada 10 segundos deja un fichero JSON con nuevos pedidos (con suciedad: duplicados, cantidades y precios negativos, clientes nulos o inexistentes y estados sin normalizar) en `Files/iberian_logistics_polyglot/streaming/landing_orders`.
2. **Spark Structured Streaming** procesa los datos en continuo:
   - **Bronze:** `stream_bronze_orders` (ingesta *append* con columnas de auditoría).
   - **Silver:** `stream_silver_orders` (mismas reglas de calidad que la capa batch, deduplicación con *watermark* e integridad referencial con un *stream-static join* contra `silver_customers`).
   - **Gold:** `stream_gold_sales_minute` (facturación por minuto, ciudad y categoría) y `stream_gold_sla_carrier` (SLA en tiempo real por operador), recalculadas en cada micro-batch con `foreachBatch`.
3. Las tablas Gold en streaming alimentan el modelo semántico Direct Lake y la página **"4. Tiempo real"** del dashboard, que se publica en la **Fabric App**.
""")

code(r"""
# =========================================================================
# STREAMING 0: CONFIGURACIÓN Y RESET (re-ejecutable)
# =========================================================================
import json, random, time, threading, uuid
from datetime import datetime, timezone
from pyspark.sql import functions as F
from pyspark.sql.types import *

DB = "iberian_logistics_db"
spark.sql(f"USE {DB}")

BASE = "Files/iberian_logistics_polyglot/streaming"
LANDING = f"{BASE}/landing_orders"
CKP = f"{BASE}/_checkpoints"

for q in spark.streams.active:
    q.stop()
try:
    notebookutils.fs.rm(BASE, True)
except Exception:
    pass
notebookutils.fs.mkdirs(LANDING)

STREAM_TABLES = ["stream_bronze_orders", "stream_silver_orders", "stream_gold_sales_minute", "stream_gold_sla_carrier"]
for t in STREAM_TABLES:
    spark.sql(f"DROP TABLE IF EXISTS {DB}.{t}")

print("Landing zone de streaming:", LANDING)
print("Checkpoints:", CKP)
""")

code(r"""
# =========================================================================
# STREAMING 1: GENERADOR DE PEDIDOS EN TIEMPO REAL (hilo en segundo plano)
# =========================================================================
customer_ids = [r.customer_id for r in spark.table(f"{DB}.silver_customers").select("customer_id").collect()]
categories = ["Electrónica", "Hogar", "Moda", "Deportes", "Alimentación"]
carriers = ["ExpressIberia", "TransNorte", "EcoLogix", "RápidoSur"]
statuses = ["DELIVERED", "IN_TRANSIT", "CANCELLED", "RETURNED", "delivered "]

RUN_ID = uuid.uuid4().hex[:6].upper()
N_BATCHES = 30          # 30 ficheros
INTERVAL_SECONDS = 10   # uno cada 10 segundos -> 5 minutos de datos en tiempo real
gen_stats = {"batches": 0, "records": 0, "finished": False}

def make_order(seq):
    promised = random.choice([1, 2, 3, 5])
    actual = max(1, promised + random.choice([-1, 0, 0, 0, 1, 2, 4]))
    r = random.random()
    cust = random.choice(customer_ids)
    if r < 0.03:
        cust = None                                   # cliente nulo
    elif r < 0.06:
        cust = f"CUST-{random.randint(900, 999):04d}"  # cliente inexistente
    qty = random.randint(1, 10)
    if random.random() < 0.04:
        qty = -3                                      # cantidad negativa
    price = round(random.uniform(15.0, 450.0), 2)
    if random.random() < 0.03:
        price = -99.99                                # precio negativo
    return {
        "order_id": f"RT-{RUN_ID}-{seq:06d}",
        "customer_id": cust,
        "event_ts": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
        "order_date": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "product_category": random.choice(categories),
        "quantity": qty,
        "unit_price": price,
        "shipping_cost": round(random.uniform(3.5, 25.0), 2),
        "carrier": random.choice(carriers),
        "delivery_status": random.choice(statuses),
        "promised_delivery_days": promised,
        "actual_delivery_days": None if random.random() < 0.03 else actual,
    }

def generator():
    seq = 0
    for b in range(N_BATCHES):
        n = random.randint(15, 40)
        recs = []
        for _ in range(n):
            seq += 1
            recs.append(make_order(seq))
        recs += [dict(x) for x in random.sample(recs, k=max(1, n // 15))]   # duplicados
        path = f"{LANDING}/orders_{datetime.now(timezone.utc):%Y%m%d_%H%M%S}_{b:03d}.json"
        notebookutils.fs.put(path, "\n".join(json.dumps(x, ensure_ascii=False) for x in recs), True)
        gen_stats["batches"] += 1
        gen_stats["records"] += len(recs)
        time.sleep(INTERVAL_SECONDS)
    gen_stats["finished"] = True

gen_thread = threading.Thread(target=generator, daemon=True)
gen_thread.start()
print(f"Generador arrancado (run {RUN_ID}): {N_BATCHES} ficheros, uno cada {INTERVAL_SECONDS}s, {len(customer_ids)} clientes válidos de referencia")
""")

code(r"""
# =========================================================================
# STREAMING 2: CAPA BRONZE EN STREAMING (readStream JSON -> Delta append)
# =========================================================================
order_schema = StructType([
    StructField("order_id", StringType()),
    StructField("customer_id", StringType()),
    StructField("event_ts", StringType()),
    StructField("order_date", StringType()),
    StructField("product_category", StringType()),
    StructField("quantity", LongType()),
    StructField("unit_price", DoubleType()),
    StructField("shipping_cost", DoubleType()),
    StructField("carrier", StringType()),
    StructField("delivery_status", StringType()),
    StructField("promised_delivery_days", LongType()),
    StructField("actual_delivery_days", LongType()),
])

bronze_stream = (
    spark.readStream
    .schema(order_schema)
    .option("maxFilesPerTrigger", 5)
    .json(LANDING)
    .withColumn("_ingestion_timestamp", F.current_timestamp())
    .withColumn("_source_file", F.col("_metadata.file_path"))
)

q_bronze = (
    bronze_stream.writeStream
    .format("delta")
    .outputMode("append")
    .option("checkpointLocation", f"{CKP}/bronze")
    .trigger(processingTime="10 seconds")
    .queryName("bronze_orders_stream")
    .toTable(f"{DB}.stream_bronze_orders")
)

while not spark.catalog.tableExists(f"{DB}.stream_bronze_orders"):
    time.sleep(5)
print("Query Bronze activa:", q_bronze.name, q_bronze.id)
""")

code(r"""
# =========================================================================
# STREAMING 3: CAPA SILVER EN STREAMING (reglas de calidad + dedup + integridad)
# =========================================================================
customers_ref = spark.table(f"{DB}.silver_customers").select("customer_id", "city", "segment")

silver_stream = (
    spark.readStream.table(f"{DB}.stream_bronze_orders")
    .withColumn("event_ts", F.to_timestamp("event_ts"))
    .filter(
        F.col("order_id").isNotNull() & F.col("customer_id").isNotNull()
        & (F.col("quantity") > 0) & (F.col("unit_price") > 0)
        & F.col("promised_delivery_days").isNotNull()
    )
    .withWatermark("event_ts", "10 minutes")
    .dropDuplicates(["order_id", "event_ts"])
    .withColumn("delivery_status", F.upper(F.trim("delivery_status")))
    .withColumn("actual_delivery_days", F.coalesce("actual_delivery_days", "promised_delivery_days"))
    .withColumn("gross_amount", F.round(F.col("quantity") * F.col("unit_price"), 2))
    .withColumn("total_order_value", F.round(F.col("gross_amount") + F.col("shipping_cost"), 2))
    .withColumn("delay_days", (F.col("actual_delivery_days") - F.col("promised_delivery_days")).cast("int"))
    .withColumn("is_on_time", F.col("actual_delivery_days") <= F.col("promised_delivery_days"))
    .join(customers_ref, "customer_id", "inner")          # integridad referencial (stream-static join)
    .withColumn("processed_at", F.current_timestamp())
    .drop("_source_file")
)

q_silver = (
    silver_stream.writeStream
    .format("delta")
    .outputMode("append")
    .option("checkpointLocation", f"{CKP}/silver")
    .trigger(processingTime="10 seconds")
    .queryName("silver_orders_stream")
    .toTable(f"{DB}.stream_silver_orders")
)

while not spark.catalog.tableExists(f"{DB}.stream_silver_orders"):
    time.sleep(5)
print("Query Silver activa:", q_silver.name, q_silver.id)
""")

code(r"""
# =========================================================================
# STREAMING 4: CAPA GOLD EN STREAMING (foreachBatch -> datamarts en tiempo real)
# =========================================================================
def refresh_gold(batch_df, batch_id):
    s = spark.table(f"{DB}.stream_silver_orders")
    sales = (
        s.filter(F.col("delivery_status") != "CANCELLED")
        .groupBy(F.window("event_ts", "1 minute").alias("w"), "city", "product_category")
        .agg(
            F.countDistinct("order_id").alias("orders"),
            F.sum("quantity").alias("units"),
            F.round(F.sum("total_order_value"), 2).alias("billed_amount"),
        )
        .select(F.col("w.start").alias("minute"), "city", "product_category", "orders", "units", "billed_amount")
    )
    sales.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"{DB}.stream_gold_sales_minute")

    sla = (
        s.groupBy("carrier")
        .agg(
            F.count("*").alias("shipments"),
            F.round(F.avg(F.col("is_on_time").cast("int")) * 100, 2).alias("sla_on_time_pct"),
            F.round(F.avg("delay_days"), 2).alias("avg_delay_days"),
            F.round(F.sum("total_order_value"), 2).alias("billed_amount"),
            F.max("event_ts").alias("last_event_ts"),
        )
        .withColumn("refreshed_at", F.current_timestamp())
        .withColumn("micro_batch_id", F.lit(batch_id))
    )
    sla.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"{DB}.stream_gold_sla_carrier")

q_gold = (
    spark.readStream.table(f"{DB}.stream_silver_orders")
    .writeStream
    .foreachBatch(refresh_gold)
    .option("checkpointLocation", f"{CKP}/gold")
    .trigger(processingTime="20 seconds")
    .queryName("gold_realtime_stream")
    .start()
)
print("Query Gold activa:", q_gold.name, q_gold.id)
""")

code(r"""
# =========================================================================
# STREAMING 5: MONITORIZACIÓN EN TIEMPO REAL
# =========================================================================
def count(t):
    try:
        return spark.table(f"{DB}.{t}").count()
    except Exception:
        return 0

t0 = time.time()
while True:
    elapsed = int(time.time() - t0)
    print(f"[{datetime.now():%H:%M:%S}] +{elapsed:3d}s | ficheros generados={gen_stats['batches']:2d} registros={gen_stats['records']:4d} "
          f"| bronze={count('stream_bronze_orders'):4d} silver={count('stream_silver_orders'):4d} "
          f"| gold_sales_minute={count('stream_gold_sales_minute'):3d} gold_sla={count('stream_gold_sla_carrier')}")
    if gen_stats["finished"] and elapsed > 30:
        time.sleep(45)   # dejar que los últimos micro-batches terminen
        break
    time.sleep(30)

for q in [q_bronze, q_silver, q_gold]:
    p = q.lastProgress or {}
    print(f"{q.name:24s} activo={q.isActive} último batch={p.get('batchId')} filas último batch={p.get('numInputRows')}")
""")

code(r"""
# =========================================================================
# STREAMING 6: RESUMEN DEL FLUJO Y PARADA CONTROLADA
# =========================================================================
b = count("stream_bronze_orders")
s = count("stream_silver_orders")
print(f"Registros generados : {gen_stats['records']}")
print(f"Bronze (streaming)  : {b}")
print(f"Silver (streaming)  : {s}")
print(f"Descartados         : {b - s} ({round(100 * (b - s) / b, 2) if b else 0} %)")

display(spark.table(f"{DB}.stream_gold_sla_carrier").orderBy("sla_on_time_pct"))
display(spark.table(f"{DB}.stream_gold_sales_minute").groupBy("minute").agg(F.sum("orders").alias("orders"), F.round(F.sum("billed_amount"), 2).alias("billed_amount")).orderBy("minute"))

# En producción las queries seguirían activas de forma continua (o el notebook se programaría).
# Para no consumir la capacidad de prueba se paran de forma controlada al terminar la demo.
for q in spark.streams.active:
    q.stop()
print("Queries de streaming detenidas. Activas:", len(spark.streams.active))
""")

nb = {
    "cells": cells,
    "metadata": {
        "kernel_info": {"name": "synapse_pyspark"},
        "kernelspec": {"name": "synapse_pyspark", "display_name": "Synapse PySpark", "language": "Python"},
        "language_info": {"name": "python"},
        "microsoft": {"language": "python", "language_group": "synapse_pyspark"},
        "dependencies": {"lakehouse": {
            "default_lakehouse": "cfbcdc88-b3e6-4f33-8593-1a9ccca3a048",
            "default_lakehouse_name": "iberian_logistics_db",
            "default_lakehouse_workspace_id": "0fc415ff-f67e-4992-bb6d-40b6852e7c6e",
            "known_lakehouses": [{"id": "cfbcdc88-b3e6-4f33-8593-1a9ccca3a048"}]}},
    },
    "nbformat": 4, "nbformat_minor": 5,
}
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)
with open(OUT_CELLS, "w", encoding="utf-8") as f:
    json.dump([{"type": c["cell_type"], "src": c["source"]} for c in cells], f, ensure_ascii=False)
print("OK", os.path.abspath(OUT))
