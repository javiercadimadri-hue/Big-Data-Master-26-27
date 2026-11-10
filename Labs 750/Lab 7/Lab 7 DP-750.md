**Lab 07: Ingest Data into Unity Catalog***(Documento de Evidencias y
Capturas)*

**Exercise 1: Set up the Solaris Energy Data Platform**

- **Task 1: Set up the Unity Catalog structure & Populate sample data:**

![](./media/media/image.png){width="6.260416666666667in"
height="1.90625in"}![](./media/media/image2.png){width="6.260416666666667in"
height="3.4375in"}

**Exercise 2: Batch Ingestion with PySpark DataFrames**

- **Task 2.1 & 2.2 --- Read the solar readings CSV & Inspect
  schema/rows:**

![](./media/media/image3.png){width="6.260416666666667in"
height="0.8229166666666666in"}![](./media/media/image4.png){width="6.260416666666667in"
height="3.1145833333333335in"}

- **Task 2.3 --- Write the DataFrame to a Delta table:**

![](./media/media/image5.png){width="6.260416666666667in"
height="0.5104166666666666in"}

- **Task 2.4 --- Verify the ingested table:**

![](./media/media/image6.png){width="6.260416666666667in"
height="1.8125in"}

**Exercise 3: SQL-Based Ingestion**

- **Task 3.1 --- Create the turbine events target table:**

![](./media/media/image7.png){width="6.260416666666667in"
height="1.1979166666666667in"}

- **Task 3.2 & 3.3 --- Load turbine events with COPY INTO & Verify
  idempotency:**

![](./media/media/image8.png){width="6.260416666666667in"
height="1.7083333333333333in"}![](./media/media/image9.png){width="6.260416666666667in"
height="3.1354166666666665in"}

- **Task 3.4 --- Build a silver summary table with CTAS:**

![](./media/media/imagea.png){width="6.260416666666667in"
height="3.28125in"}

**Exercise 4: Continuous File Ingestion with Auto Loader**

- **Simulate incoming data files:**

![](./media/media/imageb.png){width="6.260416666666667in"
height="2.6770833333333335in"}

- **Task 4.1 & 4.2 --- Configure the Auto Loader read stream & Write to
  a Delta table:**

![](./media/media/imagec.png){width="6.260416666666667in"
height="1.3645833333333333in"}

![](./media/media/imaged.png){width="6.260416666666667in"
height="1.1041666666666667in"}

- **Task 4.3 --- Verify the Auto Loader ingestion:**

![](./media/media/imagee.png){width="6.260416666666667in"
height="2.3958333333333335in"}
