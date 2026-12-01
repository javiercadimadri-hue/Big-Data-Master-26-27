# Lab 07: Ingest Data into Unity Catalog

*Documento de evidencias y capturas.*

## Exercise 1: Set up the Solaris Energy Data Platform

### Task 1 – Set up the Unity Catalog structure & populate sample data

![Estructura de Unity Catalog](./media/media/image.png)

![Datos de ejemplo cargados](./media/media/image2.png)

## Exercise 2: Batch Ingestion with PySpark DataFrames

### Task 2.1 & 2.2 – Read the solar readings CSV & inspect schema/rows

![Lectura del CSV](./media/media/image3.png)

![Esquema y filas del DataFrame](./media/media/image4.png)

### Task 2.3 – Write the DataFrame to a Delta table

![Escritura en tabla Delta](./media/media/image5.png)

### Task 2.4 – Verify the ingested table

![Verificación de la tabla](./media/media/image6.png)

## Exercise 3: SQL-Based Ingestion

### Task 3.1 – Create the turbine events target table

![Creación de la tabla destino](./media/media/image7.png)

### Task 3.2 & 3.3 – Load turbine events with COPY INTO & verify idempotency

![Carga con COPY INTO](./media/media/image8.png)

![Verificación de la idempotencia](./media/media/image9.png)

### Task 3.4 – Build a silver summary table with CTAS

![Tabla silver con CTAS](./media/media/imagea.png)

## Exercise 4: Continuous File Ingestion with Auto Loader

### Simulate incoming data files

![Simulación de ficheros entrantes](./media/media/imageb.png)

### Task 4.1 & 4.2 – Configure the Auto Loader read stream & write to a Delta table

![Configuración del stream de Auto Loader](./media/media/imagec.png)

![Escritura en tabla Delta](./media/media/imaged.png)

### Task 4.3 – Verify the Auto Loader ingestion

![Verificación de la ingesta](./media/media/imagee.png)
