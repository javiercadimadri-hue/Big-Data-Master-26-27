# **Laboratorio 04: Secure Unity Catalog Objects**

**Entorno:** Azure Databricks (NorthMart Retail)

### **1. Configuración del Grupo y Permisos a Nivel de Esquema**

Evidencia de la creación del grupo retail-analysts en el panel de
identidades de Databricks, la asignación de usuarios y la ejecución de
comandos SQL (GRANT) para autorizar el acceso al catálogo y al esquema
del laboratorio.

- ![](media/media/image.png){width="6.010416666666667in"
  height="3.3020833333333335in"}

![](media/media/image2.png){width="4.197916666666667in"
height="6.260416666666667in"}

![](media/media/image3.png){width="4.969443350831146in"
height="2.7503838582677167in"}

![](media/media/image4.png){width="5.323659230096238in"
height="4.281847112860892in"}

### **2. Función de Filtrado de Filas por Región (Row Filter)**

Evidencia de la creación de la función de filtrado a nivel de fila y su
aplicación sobre la tabla de clientes para restringir la visualización
de datos según la región del analista.

![](media/media/image5.png){width="5.125715223097113in"
height="2.5107666229221346in"}

![](media/media/image6.png){width="5.115297462817148in"
height="1.5522998687664042in"}

![](media/media/image7.png){width="5.250732720909887in"
height="4.844425853018373in"}

### **3. Enmascaramiento de Datos PII en Columnas (Column Masking)**

Evidencia de la regla de enmascaramiento dinámico sobre la columna email
para proteger la información de identificación personal (PII) durante
las consultas analíticas.

- ![](media/media/image8.png){width="5.073624234470691in"
  height="2.6670384951881014in"}

- ![](media/media/image9.png){width="5.271568241469816in"
  height="1.698153980752406in"}

- ![](media/media/imagea.png){width="5.031952099737532in"
  height="4.323520341207349in"}

- ![](media/media/imageb.png){width="5.156969597550306in"
  height="5.00069772528434in"}

### **4. Configuración de Azure Key Vault y Creación del Secreto**

Evidencia del despliegue del Azure Key Vault (kv-northmart-\...), la
configuración de las políticas de acceso para el usuario y la creación
del secreto loyalty-api-key.\
No he podido hacer esta parte porque no tenia Secret Scopès
