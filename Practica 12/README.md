**Practica 12**

**1- Creamos la base de datos y los esquemas:**

![](media/media/image.png){width="6.260416666666667in"
height="2.6041666666666665in"}

**2-Capa Bronze --- ingesta de datos en bruto**

**2.1 Crear las tablas Bronze:**

![](media/media/image2.png){width="6.260416666666667in"
height="2.3958333333333335in"}

**2.2-Bulk Insert**

![](media/media/image3.png){width="6.260416666666667in"
height="3.6979166666666665in"}

**2.3 Validar la carga**

![](media/media/image4.png){width="6.260416666666667in"
height="3.6458333333333335in"}

**2.4 Automatizar con el procedimiento bronze.load_bronze**

![](media/media/image5.png){width="6.260416666666667in"
height="3.7395833333333335in"}**Validamos**

![](media/media/image6.png){width="6.260416666666667in"
height="3.625in"}

**3.Capa Silver --- limpieza y estandarización**

**3.1-Crear las tablas Silver**

![](media/media/image7.png){width="6.260416666666667in"
height="3.6458333333333335in"}

**3.3- crm_cust_info: clientes del CRM**

![](media/media/image8.png){width="6.260416666666667in"
height="4.15625in"}

![](media/media/image9.png){width="6.260416666666667in"
height="4.239583333333333in"}![](media/media/imagea.png){width="6.260416666666667in"
height="4.125in"}![](media/media/imageb.png){width="6.260416666666667in"
height="6.041666666666667in"}![](media/media/imagec.png){width="6.260416666666667in"
height="6.114583333333333in"}

**3.4- crm_prd_info: productos del CRM**

![](media/media/imaged.png){width="6.260416666666667in"
height="3.7291666666666665in"}

![](media/media/imagee.png){width="6.260416666666667in"
height="4.260416666666667in"}

**3.5- crm_sales_details: ventas**

![](media/media/imagef.png){width="6.260416666666667in"
height="3.5416666666666665in"}![](media/media/image10.png){width="6.260416666666667in"
height="3.71875in"}

**3.6- erp_cust_az12: datos demográficos del ERP**

![](media/media/image11.png){width="6.260416666666667in"
height="4.239583333333333in"}

![](media/media/image12.png){width="6.260416666666667in"
height="4.697916666666667in"}

**3.7- erp_loc_a101: país del cliente**

![](media/media/image13.png){width="6.260416666666667in"
height="3.6354166666666665in"}

![](media/media/image14.png){width="6.260416666666667in"
height="4.114583333333333in"}

**3.8- erp_px_cat_g1v2: categorías de producto**

![](media/media/image15.png){width="6.260416666666667in"
height="3.7291666666666665in"}

![](media/media/image16.png){width="6.260416666666667in"
height="3.71875in"}

**3.9- Automatizar con el procedimiento silver.load_silver**

![](media/media/image17.png){width="6.260416666666667in"
height="4.135416666666667in"}

![](media/media/image18.png){width="6.260416666666667in"
height="4.15625in"}

**3.10- Validar la capa Silver con quality_checks_silver.sql**

![](media/media/image19.png){width="6.260416666666667in"
height="4.114583333333333in"}

**4. Capa Gold --- el modelo en estrella**

**4.2- gold.dim_customers: integrar tres tablas en un cliente**

![](media/media/image1a.png){width="6.260416666666667in"
height="2.6770833333333335in"}

**4.3- gold.dim_products: solo la versión vigente , hay que pasarlo a
tabla fisica ya que si no no va a ejecutar porque tiene uqe hacer muchas
transacciones**

![](media/media/image1b.png){width="6.260416666666667in"
height="4.40625in"}

![](media/media/image1c.png){width="6.260416666666667in"
height="2.6041666666666665in"}

**4.4- gold.fact_sales: la tabla de hechos**

![](media/media/image1d.png){width="6.260416666666667in"
height="2.625in"}

**4.5- Validar el modelo con quality_checks_gold.sql**

![](media/media/image1e.png){width="6.260416666666667in"
height="4.052083333333333in"}

**5- Orquestar la carga completa**

![](media/media/image1f.png){width="6.260416666666667in"
height="4.770833333333333in"}

**5.1- Crear el trabajo con T-SQL**

![](media/media/image20.png){width="6.260416666666667in"
height="2.2395833333333335in"}

**5.2- Probar y supervisar el trabajo**

![](media/media/image21.png){width="6.260416666666667in"
height="2.6458333333333335in"}

![](media/media/image22.png){width="6.260416666666667in"
height="2.8541666666666665in"}

**6- Explotar la capa Gold**

**6.1- Indicadores principales**

![](media/media/image23.png){width="6.260416666666667in"
height="2.9583333333333335in"}

**6.2- Rendimiento de productos: ventas por categoría**

![](media/media/image24.png){width="6.260416666666667in"
height="2.8333333333333335in"}

**6.3- Rendimiento de productos: ventas por categoría**

![](media/media/image25.png){width="6.260416666666667in"
height="3.1666666666666665in"}

**6.4- Rendimiento de productos: ventas por categoría**

![](media/media/image26.png){width="6.260416666666667in"
height="3.3645833333333335in"}

**6.5- Top 5 productos**

![](media/media/image27.png){width="6.260416666666667in"
height="3.28125in"}

**6.6- Perfil de clientes**

![](media/media/image28.png){width="6.260416666666667in"
height="2.9583333333333335in"}

**6.7- La pregunta de Finanzas: ¿son coherentes los importes?**

![](media/media/image29.png){width="6.260416666666667in"
height="3.1770833333333335in"}
