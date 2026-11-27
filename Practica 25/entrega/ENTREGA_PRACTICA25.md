# Práctica 25 · ETL en Azure Databricks con Python (PySpark)

**Alumno:** Javier Abadia · **Empresa simulada:** TechVentas S.L. · **Región:** Norway East

## 1. Entorno
- Workspace `databricks-techventas-py` (Premium, **Serverless**), grupo de recursos `rg-techventas-abadia`.
- Lenguaje: **Python (PySpark)**. Cómputo: Serverless (Spark 4.2.0, Python 3.12.3).
- Catálogo de trabajo: `databricks_techventas_py`.

![Validación del workspace Serverless Premium](capturas/01_validacion_workspace_serverless.jpg)

![Workspace databricks-techventas-py activo](capturas/03_workspace_databricks-techventas-py_activo.jpg)

![Los 5 notebooks Python importados](capturas/05_notebooks_importados.jpg)

## 2. Fase 4 · Generación de datos (`generar_datos`)
100 clientes, 20 productos y 2000 ventas con datos sucios (~10 %). Ventas por estado: Completado 1193, Devuelto 427, Pendiente 380.

![Catálogo y Volume](capturas/06_generar_datos_rutas_catalogo.jpg)

![Clientes generados](capturas/07_generar_datos_clientes.jpg)

![Ventas y distribución de estados](capturas/08_generar_datos_ventas_distribucion.jpg)

## 3. Fase 5 · Bronze (`etl_bronze`)
Ingesta tal cual (todo String) con columnas de auditoría: 2000 registros en `bronze.ventas`, más clientes y productos.

![Bronze: tablas y estados](capturas/09_bronze_tablas_y_estados.jpg)

## 4. Fase 6 · Silver (`etl_silver`)
Tipado, filtrado de inválidos, deduplicado y fechas normalizadas: **2000 → 1837 ventas (91,8 %), 163 eliminadas (8,2 %).**

![Silver: informe de calidad](capturas/10_silver_informe_calidad.jpg)

## 5. Fase 7 · Gold (`etl_gold`)
Tablas `ventas_mensual_categoria` (48), `kpi_segmento` (29), `ranking_productos` (20), `ventas_canal` (48).
**Facturación total: EUR 1.807.636,36 · Categoría top: Deportes · Canal principal: App Móvil.**

![Gold: resumen ejecutivo y tablas](capturas/11_gold_resumen_ejecutivo.jpg)

## 6. Fase 8 · Delta Lake avanzado (`delta_avanzado`)
Time Travel (v0 = 1837 registros), MERGE y OPTIMIZE (historial v0 CREATE, v1 MERGE, v2 OPTIMIZE) e inventario del lago.

![Historial con MERGE y OPTIMIZE](capturas/12_delta_historial_merge_optimize.jpg)

![Inventario del lago](capturas/13_delta_inventario_lago.jpg)

## 7. Fase 9 · Dashboard Power BI
![alt text](capturas/powerbi.png)
