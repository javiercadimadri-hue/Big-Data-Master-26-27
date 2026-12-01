# -*- coding: utf-8 -*-
"""Genera el notebook resuelto adaptado a Microsoft Fabric a partir de las celdas definidas aqui."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "notebooks", "Caso_Practico_Medallion_Polyglot_Fabric.ipynb")

cells = []
def md(s): cells.append({"cell_type": "markdown", "metadata": {}, "source": s.strip("\n")})
def code(s): cells.append({"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": s.strip("\n")})

md(r"""
# Caso Práctico Empresarial (v3 – SOLUCIÓN en Microsoft Fabric): Arquitectura Medallion Polyglot (PySpark + Scala Datasets)
**Empresa:** Iberian Cloud Logistics & E-Commerce S.L.
**Alumno/a:** Javier Abadía Alfaro
**Entorno:** Microsoft Fabric (Spark Runtime 1.3 – Spark 3.5, Delta Lake 3.x) | Lakehouse `iberian_logistics_db` | Power BI

---

### 1. Enunciado del Caso de Negocio y Objetivo Técnico
**Iberian Cloud Logistics** recibe diariamente datos de clientes y pedidos en ficheros **JSON semiestructurados con graves problemas de calidad** (duplicados, nulos, edades y precios negativos, emails sin `@` y pedidos de clientes inexistentes).

La misión es construir un pipeline extremo a extremo sobre **Delta Lake** combinando **PySpark (DataFrames)** y **Scala (`Dataset[T]` fuertemente tipados)** sobre un clúster Spark distribuido, generar **3 Datamarts en la capa Gold** y conectarlos a **Power BI**.

---

### 2. Adaptación del entorno: de Azure Databricks a Microsoft Fabric
| Concepto en el enunciado (Databricks) | Equivalente usado en Fabric |
|---|---|
| Clúster Multi-Node 1 Driver + 2 Workers | Spark Pool del workspace (Starter Pool, nodos *Medium* de 8 vCores / 56 GB). Fabric asigna driver + executors de forma dinámica; se verifica en la Spark UI (pestaña *Executors*). |
| `hive_metastore` + base de datos `iberian_logistics_db` | Lakehouse llamado **`iberian_logistics_db`** (adjuntado como Lakehouse por defecto), que actúa como base de datos en Spark SQL. |
| DBFS `dbfs:/tmp/...` | Sección `Files/iberian_logistics_polyglot/...` del Lakehouse (OneLake). |
| `dbutils.fs` | `notebookutils.fs` |
| `%python` / `%scala` / `%sql` | `%%pyspark` (lenguaje por defecto) / `%%spark` (Scala) / `%%sql` |
| Tablas Delta con `option("path", ...)` | Tablas Delta **gestionadas** en `Tables/` (así aparecen en el SQL analytics endpoint y en Power BI). |
| Conector Databricks en Power BI | Conector **Lakehouse / SQL analytics endpoint** de Fabric. |
""")

md(r"""
---
### 3. Preparación del Entorno y Verificación de Paralelismo en la Spark UI
> **TAREA DE EVIDENCIA 1 (Para el Informe):** Tras ejecutar la celda `PASO 0.2` se abre la **Spark UI** (*Spark jobs → Spark UI → pestaña Executors*) y se captura el **Driver y los Executors activos**, explicando el valor de `sc.defaultParallelism`.
""")

code(r"""
# =========================================================================
# PASO 0.1: CONFIGURACIÓN DEL LAKEHOUSE, RUTAS Y "BASE DE DATOS" (FABRIC)
# =========================================================================
from pyspark.sql import functions as F
from pyspark.sql.types import *

DB = "iberian_logistics_db"          # nombre del Lakehouse por defecto adjuntado al notebook
spark.sql(f"USE {DB}")

BASE_PATH = "Files/iberian_logistics_polyglot"     # OneLake: sección Files del Lakehouse
RAW_JSON_PATH = f"{BASE_PATH}/landing_json"
BRONZE_PATH = f"{BASE_PATH}/bronze"
SILVER_PATH = f"{BASE_PATH}/silver"
GOLD_PATH = f"{BASE_PATH}/gold"

# Limpieza para que el notebook sea re-ejecutable (equivalente a dbutils.fs.rm + DROP DATABASE CASCADE)
try:
    notebookutils.fs.rm(BASE_PATH, True)
except Exception as e:
    print(f"(Nada que borrar en {BASE_PATH})")
notebookutils.fs.mkdirs(RAW_JSON_PATH)

for t in ["bronze_customers", "bronze_orders_shipments", "silver_customers", "silver_orders_shipments",
          "gold_dm_sales_performance", "gold_dm_logistics_sla", "gold_dm_customer_360_rfm"]:
    spark.sql(f"DROP TABLE IF EXISTS {DB}.{t}")

print(f"Lakehouse activo: {spark.catalog.currentDatabase()}")
print(f"Entorno inicializado en: {BASE_PATH}")
""")

code(r"""
# =========================================================================
# PASO 0.2: VERIFICACIÓN DEL CLÚSTER Y REPARTO POR EXECUTORS
# =========================================================================
import socket

sc = spark.sparkContext
print("=================================================================")
print(f"1. Nombre de la Aplicación Spark : {sc.appName}")
print(f"2. Paralelismo por defecto       : {sc.defaultParallelism} cores totales en Executors")
print(f"3. Particiones Shuffle SQL       : {spark.conf.get('spark.sql.shuffle.partitions')}")
print(f"4. Versión de Spark              : {spark.version}")
print(f"5. Dynamic allocation            : {spark.conf.get('spark.dynamicAllocation.enabled', 'n/a')}")
print(f"6. Executors (min / max)         : {spark.conf.get('spark.dynamicAllocation.minExecutors', 'n/a')} / {spark.conf.get('spark.dynamicAllocation.maxExecutors', 'n/a')}")
print(f"7. Cores por executor            : {spark.conf.get('spark.executor.cores', 'n/a')}")
print(f"8. Memoria por executor          : {spark.conf.get('spark.executor.memory', 'n/a')}")
print("=================================================================")

def inspect_executor_partition(index, iterator):
    hostname = socket.gethostname()
    ip_addr = socket.gethostbyname(hostname)
    count = sum(1 for _ in iterator)
    yield (index, hostname, ip_addr, count)

rdd_test = sc.parallelize(range(1, 10001), numSlices=8)
partition_distribution = rdd_test.mapPartitionsWithIndex(inspect_executor_partition).collect()

df_executors = spark.createDataFrame(
    partition_distribution,
    ["partition_id", "worker_hostname", "worker_ip", "records_processed"]
)

display(df_executors)
df_executors.groupBy("worker_hostname").agg(F.count("*").alias("particiones"), F.sum("records_processed").alias("registros")).show(truncate=False)
""")

md(r"""
---
### 4. Generación de las 2 Fuentes de Datos Sucias en JSON (sin modificar la lógica)
- `raw_customers.json` (167 registros brutos)
- `raw_orders_shipments.json` (853 registros brutos)

Único cambio respecto al original: `dbutils.fs.put` → `notebookutils.fs.put`.
""")

code(r"""
# =========================================================================
# PASO 1: GENERACIÓN DE LOS 2 FICHEROS JSON SUCIOS (EJECUTAR DIRECTAMENTE)
# =========================================================================
import json
import random
from datetime import datetime, timedelta

random.seed(42)

cities = ["Madrid", "Barcelona", "Valencia", "Sevilla", "Bilbao", "Zaragoza", "Málaga"]
segments_dirty = ["VIP", " vip ", "Estándar", "ESTANDAR", "Básico", "basico", None]

customers_data = []
for i in range(1, 151):
    cust_id = f"CUST-{i:04d}"
    city = random.choice(cities)
    segment = random.choice(segments_dirty)
    age = random.randint(20, 70)
    email = f"cliente{i}@iberianlogistics.es"

    if i % 15 == 0:
        age = -10
    elif i % 23 == 0:
        age = 999
    if i % 18 == 0:
        email = "correo_invalido_sin_arroba.com"

    record = {
        "customer_id": cust_id,
        "full_name": f"Cliente {i}",
        "email": email,
        "city": city,
        "segment": segment,
        "age": int(age),
        "signup_date": (datetime(2025, 1, 1) + timedelta(days=random.randint(0, 300))).strftime("%Y-%m-%d")
    }
    customers_data.append(record)
    if i % 12 == 0:
        customers_data.append(record.copy())

for _ in range(5):
    customers_data.append({
        "customer_id": None,
        "full_name": "Usuario Fantasma",
        "email": "null_user@error.es",
        "city": "Madrid",
        "segment": "VIP",
        "age": 35,
        "signup_date": "2025-05-10"
    })

notebookutils.fs.put(f"{RAW_JSON_PATH}/raw_customers.json", "\n".join([json.dumps(r, ensure_ascii=False) for r in customers_data]), True)

categories = ["Electrónica", "Hogar", "Moda", "Deportes", "Alimentación"]
carriers = ["ExpressIberia", "TransNorte", "EcoLogix", "RápidoSur"]
statuses = ["DELIVERED", "IN_TRANSIT", "CANCELLED", "RETURNED", "delivered "]

orders_data = []
base_date = datetime(2026, 1, 1)

for j in range(1, 801):
    order_id = f"ORD-{j:05d}"
    cust_id = f"CUST-{random.randint(1, 160):04d}"
    category = random.choice(categories)
    carrier = random.choice(carriers)
    status = random.choice(statuses)
    qty = random.randint(1, 10)
    unit_price = round(random.uniform(15.0, 450.0), 2)
    shipping_cost = round(random.uniform(3.5, 25.0), 2)
    promised_days = random.choice([1, 2, 3, 5])
    actual_days = max(1, promised_days + random.choice([-1, 0, 0, 0, 1, 2, 4]))

    if j % 20 == 0:
        qty = -3
    if j % 25 == 0:
        unit_price = -99.99
    if j % 30 == 0:
        cust_id = None
    if j % 40 == 0:
        actual_days = None

    order_rec = {
        "order_id": order_id,
        "customer_id": cust_id,
        "order_date": (base_date + timedelta(days=random.randint(0, 280))).strftime("%Y-%m-%d"),
        "product_category": category,
        "quantity": int(qty),
        "unit_price": float(unit_price),
        "shipping_cost": float(shipping_cost),
        "carrier": carrier,
        "delivery_status": status,
        "promised_delivery_days": int(promised_days),
        "actual_delivery_days": int(actual_days) if actual_days is not None else None
    }
    orders_data.append(order_rec)
    if j % 15 == 0:
        orders_data.append(order_rec.copy())

notebookutils.fs.put(f"{RAW_JSON_PATH}/raw_orders_shipments.json", "\n".join([json.dumps(r, ensure_ascii=False) for r in orders_data]), True)

print(f"Ficheros generados en {RAW_JSON_PATH}:")
print(f" - raw_customers.json: {len(customers_data)} filas")
print(f" - raw_orders_shipments.json: {len(orders_data)} filas")
""")

md(r"""
---
### 5. EJERCICIO 1 - CAPA BRONZE (PySpark): Ingesta de JSON a Delta Tables
1. Leer `raw_customers.json` y `raw_orders_shipments.json`.
2. Añadir `_ingestion_timestamp` (`F.current_timestamp()`) y `_source_file` (`F.col("_metadata.file_path")`).
3. `.repartition(4)` para distribuir la escritura entre los executors.
4. Guardar en `delta` (modo `overwrite`) como `iberian_logistics_db.bronze_customers` y `iberian_logistics_db.bronze_orders_shipments`.

*Nota Fabric:* las tablas se guardan como tablas Delta gestionadas (`Tables/`). Adicionalmente se deja una copia Delta en `Files/.../bronze/` para respetar la ruta `BRONZE_PATH` del enunciado.
""")

code(r"""
# =========================================================================
# EJERCICIO 1: INGESTA EN CAPA BRONZE (PySpark)
# =========================================================================

# 1.1 Clientes
df_bronze_customers = (
    spark.read
    .format("json")
    .load(f"{RAW_JSON_PATH}/raw_customers.json")
    .withColumn("_ingestion_timestamp", F.current_timestamp())
    .withColumn("_source_file", F.col("_metadata.file_path"))
    .repartition(4)
)

# 1.2 Guardado Delta (tabla gestionada + copia en la ruta BRONZE_PATH)
df_bronze_customers.write.format("delta").mode("overwrite").option("overwriteSchema", "true") \
    .saveAsTable(f"{DB}.bronze_customers")
df_bronze_customers.write.format("delta").mode("overwrite").save(f"{BRONZE_PATH}/customers")

# 1.3 Pedidos / envíos
df_bronze_orders = (
    spark.read
    .format("json")
    .load(f"{RAW_JSON_PATH}/raw_orders_shipments.json")
    .withColumn("_ingestion_timestamp", F.current_timestamp())
    .withColumn("_source_file", F.col("_metadata.file_path"))
    .repartition(4)
)

# 1.4 Guardado Delta
df_bronze_orders.write.format("delta").mode("overwrite").option("overwriteSchema", "true") \
    .saveAsTable(f"{DB}.bronze_orders_shipments")
df_bronze_orders.write.format("delta").mode("overwrite").save(f"{BRONZE_PATH}/orders_shipments")

# Verificación
print("Filas en bronze_customers:", spark.table(f"{DB}.bronze_customers").count())
print("Filas en bronze_orders_shipments:", spark.table(f"{DB}.bronze_orders_shipments").count())
print("Particiones escritas (clientes):", df_bronze_customers.rdd.getNumPartitions())
spark.table(f"{DB}.bronze_customers").printSchema()
spark.table(f"{DB}.bronze_orders_shipments").printSchema()
""")

md(r"""
---
### 6. EJERCICIO 2 - AUDITORÍA DE CALIDAD EN BRONZE (PySpark)
Conteo de filas sucias (claves nulas, edades fuera de `[18, 100]`, cantidades o precios `<= 0`, emails sin `@`, duplicados sobre claves no nulas). Los resultados se guardan también en un DataFrame para la tabla comparativa del informe.
""")

code(r"""
# =========================================================================
# EJERCICIO 2: AUDITORÍA DE CALIDAD EN CAPA BRONZE
# =========================================================================
df_bc = spark.table(f"{DB}.bronze_customers")
df_bo = spark.table(f"{DB}.bronze_orders_shipments")

def dup_count(df, key):
    # filas sobrantes = filas con clave no nula - claves distintas no nulas
    nn = df.filter(F.col(key).isNotNull())
    return nn.count() - nn.select(key).distinct().count()

# 2.1 Clientes
c_total = df_bc.count()
c_null_id = df_bc.filter(F.col("customer_id").isNull() | (F.trim(F.col("customer_id")) == "")).count()
c_bad_age = df_bc.filter(F.col("age").isNull() | (F.col("age") < 18) | (F.col("age") > 100)).count()
c_bad_email = df_bc.filter(~F.col("email").contains("@") | F.col("email").isNull()).count()
c_null_segment = df_bc.filter(F.col("segment").isNull()).count()
c_dups = dup_count(df_bc, "customer_id")

print("===== bronze_customers =====")
print(f"Total filas                      : {c_total}")
print(f"customer_id nulo/vacío           : {c_null_id}")
print(f"Edad fuera de [18,100]           : {c_bad_age}")
print(f"Email sin '@'                    : {c_bad_email}")
print(f"Segmento nulo                    : {c_null_segment}")
print(f"Duplicados (customer_id no nulo) : {c_dups}")
df_bc.groupBy("segment").count().orderBy("segment").show()

# 2.2 Pedidos
o_total = df_bo.count()
o_null_order = df_bo.filter(F.col("order_id").isNull()).count()
o_null_cust = df_bo.filter(F.col("customer_id").isNull()).count()
o_bad_qty = df_bo.filter(F.col("quantity") <= 0).count()
o_bad_price = df_bo.filter(F.col("unit_price") <= 0).count()
o_null_actual = df_bo.filter(F.col("actual_delivery_days").isNull()).count()
o_dups = dup_count(df_bo, "order_id")
o_orphans = (df_bo.filter(F.col("customer_id").isNotNull())
             .join(df_bc.select("customer_id").distinct(), "customer_id", "left_anti").count())

print("===== bronze_orders_shipments =====")
print(f"Total filas                         : {o_total}")
print(f"order_id nulo                       : {o_null_order}")
print(f"customer_id nulo                    : {o_null_cust}")
print(f"quantity <= 0                       : {o_bad_qty}")
print(f"unit_price <= 0                     : {o_bad_price}")
print(f"actual_delivery_days nulo           : {o_null_actual}")
print(f"Duplicados (order_id)               : {o_dups}")
print(f"Pedidos de clientes inexistentes    : {o_orphans}")
df_bo.groupBy("delivery_status").count().orderBy("delivery_status").show()

audit_rows = [
    ("bronze_customers", "total_filas", c_total), ("bronze_customers", "customer_id_nulo", c_null_id),
    ("bronze_customers", "edad_fuera_rango", c_bad_age), ("bronze_customers", "email_sin_arroba", c_bad_email),
    ("bronze_customers", "segmento_nulo", c_null_segment), ("bronze_customers", "duplicados", c_dups),
    ("bronze_orders_shipments", "total_filas", o_total), ("bronze_orders_shipments", "order_id_nulo", o_null_order),
    ("bronze_orders_shipments", "customer_id_nulo", o_null_cust), ("bronze_orders_shipments", "quantity_no_positiva", o_bad_qty),
    ("bronze_orders_shipments", "unit_price_no_positivo", o_bad_price), ("bronze_orders_shipments", "actual_days_nulo", o_null_actual),
    ("bronze_orders_shipments", "duplicados", o_dups), ("bronze_orders_shipments", "cliente_inexistente", o_orphans),
]
df_audit = spark.createDataFrame(audit_rows, ["tabla", "chequeo", "filas"])
df_audit.write.format("delta").mode("overwrite").saveAsTable(f"{DB}.audit_bronze_quality")
display(df_audit)
""")

md(r"""
---
### 7. EJERCICIO 3 - CAPA SILVER (Scala `Dataset[T]`): Limpieza con Tipado Fuerte en la JVM
En Fabric, las celdas Scala se marcan con la magia `%%spark`. Se mantiene el patrón `object SilverRules extends Serializable` para evitar `Task not serializable` al enviar las funciones a los executors.

Reglas aplicadas:
- **Clientes:** `customer_id` no nulo ni vacío y edad en `[18, 100]`. `segment` se normaliza (trim, mayúsculas, sin tildes) a `VIP`, `BASICO` o `ESTANDAR` (los nulos pasan a `ESTANDAR`, el segmento por defecto). El `email` se normaliza a minúsculas y, si no contiene `@`, se deja a `null` (el cliente es válido pero su email no es contactable).
- **Pedidos:** `order_id` y `customer_id` no nulos, `quantity > 0` y `unit_price > 0.0`. `actual_delivery_days` nulo se imputa con `promised_delivery_days`. `delivery_status` se normaliza (trim + mayúsculas: `"delivered "` → `DELIVERED`). Se calculan `gross_amount = quantity * unit_price`, `total_order_value = gross_amount + shipping_cost`, `delay_days = actual - promised` y `is_on_time = actual <= promised`.
""")

code(r"""
%%spark
// =========================================================================
// object SilverRules extends Serializable` para evitar `Task not serializable` al enviar las funciones a los executors.

Reglas aplicadas:
- **Clientes:** `customer_id` no nulo ni vacío y edad en `[18, 100]`. `segment` se normaliza (trim, mayúsculas, sin tildes) a `VIP`, `BASICO` o `ESTANDAR` (los nulos pasan a `ESTANDAR`, el segmento por defecto). El `email` se normaliza a minúsculas y, si no contiene `@`, se deja a `null` (el cliente es válido pero su email no es contactable).
- **Pedidos:** `order_id` y `customer_id` no nulos, `quantity > 0` y `unit_price > 0.0`. `actual_delivery_days` nulo se imputa con `promised_delivery_days`. `delivery_status` se normaliza (trim + mayúsculas: `"delivered "` → `DELIVERED`). Se calculan `gross_amount = quantity * unit_price`, `total_order_value = gross_amount + shipping_cost`, `delay_days = actual - promised` y `is_on_time = actual <= promised`.
""")

code(r"""
%%spark
// =========================================================================
// PASO 3.1: CONTRATOS DE DATOS Y REGLAS EN SCALA
// =========================================================================
import org.apache.spark.sql.SparkSession
import org.apache.spark.sql.functions._
import java.sql.{Date, Timestamp}
import java.time.LocalDate
import spark.implicits._

case class CustomerRaw(
  customer_id: String,
  full_name: String,
  email: String,
  city: String,
  segment: String,
  age: Option[Long],
  signup_date: String,
  _ingestion_timestamp: java.sql.Timestamp,
  _source_file: String
)  ; org.apache.spark.sql.catalyst.encoders.OuterScopes.addOuterScope(this)

case class CustomerSilver(
  customer_id: String,
  full_name: String,
  email: String,
  city: String,
  segment: String,
  age: Int,
  signup_date: java.sql.Date,
  processed_at: java.sql.Timestamp
)  ; org.apache.spark.sql.catalyst.encoders.OuterScopes.addOuterScope(this)

case class OrderRaw(
  order_id: String,
  customer_id: String,
  order_date: String,
  product_category: String,
  quantity: Option[Long],
  unit_price: Option[Double],
  shipping_cost: Option[Double],
  carrier: String,
  delivery_status: String,
  promised_delivery_days: Option[Long],
  actual_delivery_days: Option[Long],
  _ingestion_timestamp: java.sql.Timestamp,
  _source_file: String
)  ; org.apache.spark.sql.catalyst.encoders.OuterScopes.addOuterScope(this)

case class OrderSilver(
  order_id: String,
  customer_id: String,
  order_date: java.sql.Date,
  product_category: String,
  quantity: Int,
  unit_price: Double,
  shipping_cost: Double,
  gross_amount: Double,
  total_order_value: Double,
  carrier: String,
  delivery_status: String,
  promised_delivery_days: Int,
  actual_delivery_days: Int,
  delay_days: Int,
  is_on_time: Boolean,
  processed_at: java.sql.Timestamp
)  ; org.apache.spark.sql.catalyst.encoders.OuterScopes.addOuterScope(this)

object SilverRules extends Serializable {

  private def notBlank(s: String): Boolean = s != null && s.trim.nonEmpty

  private def stripAccents(s: String): String =
    java.text.Normalizer.normalize(s, java.text.Normalizer.Form.NFD).replaceAll("\\p{M}", "")

  private def round2(d: Double): Double = BigDecimal(d).setScale(2, BigDecimal.RoundingMode.HALF_UP).toDouble

  def normalizeSegment(raw: String): String = {
    val s = Option(raw).map(x => stripAccents(x.trim).toUpperCase).getOrElse("")
    s match {
      case "VIP"      => "VIP"
      case "BASICO"   => "BASICO"
      case "ESTANDAR" => "ESTANDAR"
      case _          => "ESTANDAR"   // nulos / desconocidos -> segmento por defecto
    }
  }

  // 3.1 Validación de cliente
  def isValidCustomer(c: CustomerRaw): Boolean =
    notBlank(c.customer_id) && c.age.exists(a => a >= 18 && a <= 100)

  // 3.2 Transformación a CustomerSilver
  def toCustomerSilver(c: CustomerRaw): CustomerSilver = {
    val cleanEmail = Option(c.email).map(_.trim.toLowerCase).filter(_.contains("@")).orNull
    CustomerSilver(
      customer_id  = c.customer_id.trim,
      full_name    = Option(c.full_name).map(_.trim).orNull,
      email        = cleanEmail,
      city         = Option(c.city).map(_.trim).orNull,
      segment      = normalizeSegment(c.segment),
      age          = c.age.get.toInt,
      signup_date  = Option(c.signup_date).map(d => Date.valueOf(LocalDate.parse(d.trim))).orNull,
      processed_at = new Timestamp(System.currentTimeMillis())
    )
  }

  // 3.3 Validación de pedido
  def isValidOrder(o: OrderRaw): Boolean =
    notBlank(o.order_id) && notBlank(o.customer_id) &&
    o.quantity.exists(_ > 0) && o.unit_price.exists(_ > 0.0) &&
    o.promised_delivery_days.isDefined && notBlank(o.order_date)

  // 3.4 Transformación a OrderSilver
  def toOrderSilver(o: OrderRaw): OrderSilver = {
    val qty      = o.quantity.get.toInt
    val price    = o.unit_price.get
    val shipping = o.shipping_cost.getOrElse(0.0)
    val promised = o.promised_delivery_days.get.toInt
    val actual   = o.actual_delivery_days.map(_.toInt).getOrElse(promised)   // imputación
    val gross    = round2(qty * price)
    OrderSilver(
      order_id               = o.order_id.trim,
      customer_id            = o.customer_id.trim,
      order_date             = Date.valueOf(LocalDate.parse(o.order_date.trim)),
      product_category       = Option(o.product_category).map(_.trim).orNull,
      quantity               = qty,
      unit_price             = price,
      shipping_cost          = shipping,
      gross_amount           = gross,
      total_order_value      = round2(gross + shipping),
      carrier                = Option(o.carrier).map(_.trim).orNull,
      delivery_status        = Option(o.delivery_status).map(_.trim.toUpperCase).orNull,
      promised_delivery_days = promised,
      actual_delivery_days   = actual,
      delay_days             = actual - promised,
      is_on_time             = actual <= promised,
      processed_at           = new Timestamp(System.currentTimeMillis())
    )
  }
}

println("Case classes y estructura SilverRules definidas.")
""")

code(r"""
%%spark
// =========================================================================
// EJERCICIO 3.2: EJECUCIÓN DE DATASETS EN SCALA Y GUARDADO EN DELTA (SILVER)
// =========================================================================
import spark.implicits._

val db = "iberian_logistics_db"
val silverPathBase = "Files/iberian_logistics_polyglot/silver"

// 1. Lectura tipada de Clientes desde Bronze
val dsCustomersRaw = spark
  .table(s"$db.bronze_customers")
  .as[CustomerRaw]

// 3.5 filter -> dropDuplicates -> map
val dsCustomersSilver: org.apache.spark.sql.Dataset[CustomerSilver] = dsCustomersRaw
  .filter(c => SilverRules.isValidCustomer(c))
  .dropDuplicates("customer_id")
  .map(c => SilverRules.toCustomerSilver(c))

dsCustomersSilver.write
  .format("delta")
  .mode("overwrite")
  .option("overwriteSchema", "true")
  .saveAsTable(s"$db.silver_customers")

// 2. Lectura tipada de Pedidos desde Bronze
val dsOrdersRaw = spark
  .table(s"$db.bronze_orders_shipments")
  .as[OrderRaw]

// 3.6 filter -> dropDuplicates -> map
val dsOrdersClean: org.apache.spark.sql.Dataset[OrderSilver] = dsOrdersRaw
  .filter(o => SilverRules.isValidOrder(o))
  .dropDuplicates("order_id")
  .map(o => SilverRules.toOrderSilver(o))

// 3.7 Integridad referencial con joinWith (inner) contra silver_customers
val dsCustomersSilverSaved = spark.table(s"$db.silver_customers").as[CustomerSilver]
val dsOrdersSilverValid: org.apache.spark.sql.Dataset[OrderSilver] = dsOrdersClean
  .joinWith(dsCustomersSilverSaved, dsOrdersClean("customer_id") === dsCustomersSilverSaved("customer_id"), "inner")
  .map { case (order, _) => order }

dsOrdersSilverValid.write
  .format("delta")
  .mode("overwrite")
  .option("overwriteSchema", "true")
  .saveAsTable(s"$db.silver_orders_shipments")

// Copia Delta en la ruta SILVER_PATH del enunciado
spark.table(s"$db.silver_customers").write.format("delta").mode("overwrite").save(s"$silverPathBase/customers")
spark.table(s"$db.silver_orders_shipments").write.format("delta").mode("overwrite").save(s"$silverPathBase/orders_shipments")

val nOrdersClean = dsOrdersClean.count()
println(s"Total Clientes en Silver: ${spark.table(s"$db.silver_customers").count()}")
println(s"Pedidos tras reglas + dedup (antes de integridad referencial): $nOrdersClean")
println(s"Total Pedidos Válidos en Silver: ${spark.table(s"$db.silver_orders_shipments").count()}")
spark.table(s"$db.silver_customers").groupBy("segment").count().orderBy("segment").show()
spark.table(s"$db.silver_orders_shipments").groupBy("delivery_status").count().orderBy("delivery_status").show()
""")

md(r"""
---
### 8. EJERCICIO 4 - CAPA GOLD (PySpark): Creación de los 3 Datamarts para Power BI
Criterio RFM usado (`rfm_tier`), con fecha de referencia = última fecha de pedido del dataset (snapshot reproducible) y umbrales por percentiles calculados sobre los propios datos:
- **At Risk / Churn:** `recency_days > 90` (más de 3 meses sin comprar).
- **Champion:** `recency_days <= 45`, `frequency_orders >= P75(frecuencia)` y `monetary_ltv >= P75(LTV)`.
- **Loyal High-Value:** `monetary_ltv >= P50(LTV)` y `frequency_orders >= P50(frecuencia)`.
- **Regular:** resto.
""")

code(r"""
# =========================================================================
# EJERCICIO 4: CONSTRUCCIÓN DE LOS 3 DATAMARTS EN CAPA GOLD (PySpark)
# =========================================================================
df_cust_silver = spark.table(f"{DB}.silver_customers")
df_ord_silver = spark.table(f"{DB}.silver_orders_shipments")

# 4.1 Join pedidos-clientes
df_enriched = (
    df_ord_silver.alias("o")
    .join(df_cust_silver.alias("c"), F.col("o.customer_id") == F.col("c.customer_id"), "inner")
    .select(
        "o.*",
        F.col("c.full_name"), F.col("c.city"), F.col("c.segment"), F.col("c.age"),
        F.date_format(F.col("o.order_date"), "yyyy-MM").alias("year_month")
    )
    .drop("processed_at")
    .cache()
)
print("Filas enriquecidas:", df_enriched.count())

# 4.2 Datamart 1 - Rendimiento comercial
df_dm_sales = (
    df_enriched.filter(F.col("delivery_status") != "CANCELLED")
    .groupBy("year_month", "city", "segment", "product_category")
    .agg(
        F.countDistinct("order_id").alias("total_orders"),
        F.sum("quantity").alias("total_units_sold"),
        F.round(F.sum("gross_amount"), 2).alias("total_gross_revenue"),
        F.round(F.sum("total_order_value"), 2).alias("total_billed_amount"),
    )
    .withColumn("avg_order_ticket", F.round(F.col("total_billed_amount") / F.col("total_orders"), 2))
    .orderBy("year_month", "city", "segment", "product_category")
)
df_dm_sales.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"{DB}.gold_dm_sales_performance")

# 4.3 Datamart 2 - SLA logístico
df_dm_sla = (
    df_enriched
    .groupBy("carrier", "city", "delivery_status")
    .agg(
        F.count("order_id").alias("total_shipments"),
        F.round(F.avg("promised_delivery_days"), 2).alias("avg_promised_days"),
        F.round(F.avg("actual_delivery_days"), 2).alias("avg_actual_days"),
        F.round(F.avg("delay_days"), 2).alias("avg_delay_days"),
        F.round(F.avg(F.col("is_on_time").cast("int")) * 100, 2).alias("sla_on_time_pct"),
        F.round(F.avg("shipping_cost"), 2).alias("avg_shipping_cost"),
    )
    .orderBy("carrier", "city", "delivery_status")
)
df_dm_sla.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"{DB}.gold_dm_logistics_sla")

# 4.4 Datamart 3 - Cliente 360 / RFM
df_valid = df_enriched.filter(F.col("delivery_status") != "CANCELLED")
reference_date = df_valid.agg(F.max("order_date")).first()[0]
print("Fecha de referencia RFM:", reference_date)

df_rfm_base = (
    df_valid.groupBy("customer_id", "full_name", "city", "segment", "age")
    .agg(
        F.countDistinct("order_id").alias("frequency_orders"),
        F.round(F.sum("total_order_value"), 2).alias("monetary_ltv"),
        F.round(F.avg("total_order_value"), 2).alias("avg_ticket"),
        F.max("order_date").alias("last_order_date"),
        F.round(F.avg(F.col("is_on_time").cast("int")) * 100, 2).alias("customer_on_time_experience_pct"),
    )
    .withColumn("recency_days", F.datediff(F.lit(reference_date), F.col("last_order_date")))
)

q = df_rfm_base.approxQuantile(["frequency_orders", "monetary_ltv"], [0.5, 0.75], 0.0)
f50, f75 = q[0]
m50, m75 = q[1]
print(f"Umbrales -> frecuencia P50={f50}, P75={f75} | LTV P50={m50}, P75={m75}")

df_dm_rfm = (
    df_rfm_base.withColumn(
        "rfm_tier",
        F.when(F.col("recency_days") > 90, "At Risk / Churn")
         .when((F.col("recency_days") <= 45) & (F.col("frequency_orders") >= f75) & (F.col("monetary_ltv") >= m75), "Champion")
         .when((F.col("monetary_ltv") >= m50) & (F.col("frequency_orders") >= f50), "Loyal High-Value")
         .otherwise("Regular")
    )
    .withColumn("rfm_reference_date", F.lit(reference_date).cast("date"))
    .orderBy(F.desc("monetary_ltv"))
)
df_dm_rfm.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"{DB}.gold_dm_customer_360_rfm")

for t in ["gold_dm_sales_performance", "gold_dm_logistics_sla", "gold_dm_customer_360_rfm"]:
    print(f"{t}: {spark.table(f'{DB}.{t}').count()} filas")
display(spark.table(f"{DB}.gold_dm_customer_360_rfm").groupBy("rfm_tier").count())
""")

md(r"""
---
### 9. EJERCICIO 5 - RESOLUCIÓN DE LAS 4 PREGUNTAS DE NEGOCIO (Spark SQL) + OPTIMIZACIÓN DELTA
""")

code(r"""
%%sql
-- 5.1 (PREGUNTA 1): Top 5 Ciudad + Categoría por facturación total y su ticket medio
SELECT city,
       product_category,
       ROUND(SUM(total_billed_amount), 2)                     AS facturacion_total,
       SUM(total_orders)                                      AS pedidos,
       ROUND(SUM(total_billed_amount) / SUM(total_orders), 2) AS ticket_medio
FROM iberian_logistics_db.gold_dm_sales_performance
GROUP BY city, product_category
ORDER BY facturacion_total DESC
LIMIT 5
""")

code(r"""
%%sql
-- 5.2 (PREGUNTA 2): Operador con peor % SLA On-Time en envíos DELIVERED y su retraso medio
SELECT carrier,
       SUM(total_shipments)                                                      AS envios_delivered,
       ROUND(SUM(sla_on_time_pct * total_shipments) / SUM(total_shipments), 2)   AS sla_on_time_pct,
       ROUND(SUM(avg_delay_days * total_shipments) / SUM(total_shipments), 2)    AS retraso_medio_dias
FROM iberian_logistics_db.gold_dm_logistics_sla
WHERE delivery_status = 'DELIVERED'
GROUP BY carrier
ORDER BY sla_on_time_pct ASC
""")

code(r"""
%%sql
-- 5.3 (PREGUNTA 3): Clientes y LTV acumulado por rfm_tier
SELECT rfm_tier,
       COUNT(*)                                                           AS clientes,
       ROUND(SUM(monetary_ltv), 2)                                        AS ltv_acumulado,
       ROUND(100 * SUM(monetary_ltv) / SUM(SUM(monetary_ltv)) OVER (), 2) AS pct_ltv_total,
       ROUND(AVG(recency_days), 1)                                        AS recencia_media_dias
FROM iberian_logistics_db.gold_dm_customer_360_rfm
GROUP BY rfm_tier
ORDER BY ltv_acumulado DESC
""")

code(r"""
%%sql
-- 5.4 (PREGUNTA 4): % de pedidos (y clientes) de Bronze descartados al pasar a Silver
SELECT 'pedidos' AS entidad,
       b.n AS filas_bronze, s.n AS filas_silver, b.n - s.n AS descartadas,
       ROUND(100 * (b.n - s.n) / b.n, 2) AS pct_descartado
FROM (SELECT COUNT(*) n FROM iberian_logistics_db.bronze_orders_shipments) b
CROSS JOIN (SELECT COUNT(*) n FROM iberian_logistics_db.silver_orders_shipments) s
UNION ALL
SELECT 'clientes',
       b.n, s.n, b.n - s.n, ROUND(100 * (b.n - s.n) / b.n, 2)
FROM (SELECT COUNT(*) n FROM iberian_logistics_db.bronze_customers) b
CROSS JOIN (SELECT COUNT(*) n FROM iberian_logistics_db.silver_customers) s
""")

code(r"""
%%sql
-- 5.5: OPTIMIZE + ZORDER BY sobre las 3 tablas Gold (compacta los Parquet escritos por los executors)
OPTIMIZE iberian_logistics_db.gold_dm_sales_performance ZORDER BY (year_month, city);
OPTIMIZE iberian_logistics_db.gold_dm_logistics_sla     ZORDER BY (carrier);
OPTIMIZE iberian_logistics_db.gold_dm_customer_360_rfm  ZORDER BY (rfm_tier, customer_id);
""")

code(r"""
%%sql
-- Evidencia de la optimización: historial Delta de una tabla Gold
DESCRIBE HISTORY iberian_logistics_db.gold_dm_sales_performance
""")

code(r"""
# =========================================================================
# EXTRA: export de las tablas Gold a CSV en Files/ (respaldo para Power BI y para la entrega)
# =========================================================================
for t in ["gold_dm_sales_performance", "gold_dm_logistics_sla", "gold_dm_customer_360_rfm", "audit_bronze_quality"]:
    (spark.table(f"{DB}.{t}").coalesce(1).write.mode("overwrite")
        .option("header", "true").csv(f"{GOLD_PATH}/csv/{t}"))
print(notebookutils.fs.ls(f"{GOLD_PATH}/csv"))
""")

md(r"""
---
### 10. Conexión con Power BI Desktop y Entregables
1. Power BI Desktop → *Obtener datos* → **Lakehouses de OneLake** (o SQL analytics endpoint) → `iberian_logistics_db`.
2. Se importan las 3 tablas Gold (`gold_dm_sales_performance`, `gold_dm_logistics_sla`, `gold_dm_customer_360_rfm`).
3. Dashboard de 3 páginas: Comercial/Ventas, Operaciones/SLA Logístico, Fidelización/RFM.
4. Entregables: este notebook ejecutado, el `.pbix` y el Informe Ejecutivo en PDF.
""")

nb = {
    "cells": cells,
    "metadata": {
        "kernel_info": {"name": "synapse_pyspark"},
        "kernelspec": {"name": "synapse_pyspark", "display_name": "Synapse PySpark", "language": "Python"},
        "language_info": {"name": "python"},
        "microsoft": {"language": "python", "language_group": "synapse_pyspark"},
        "dependencies": {
            "lakehouse": {
                "default_lakehouse": "cfbcdc88-b3e6-4f33-8593-1a9ccca3a048",
                "default_lakehouse_name": "iberian_logistics_db",
                "default_lakehouse_workspace_id": "0fc415ff-f67e-4992-bb6d-40b6852e7c6e",
                "known_lakehouses": [{"id": "cfbcdc88-b3e6-4f33-8593-1a9ccca3a048"}],
            }
        },
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)
print("Notebook escrito en", os.path.abspath(OUT))
