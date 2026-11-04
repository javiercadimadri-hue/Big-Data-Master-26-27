# **Laboratorio 05: Gobernanza de Objetos en Unity Catalog**

**Compañía:** AutoSphere AG (Plataforma de Datos de Vehículos
Conectados)

**Plataforma:** Azure Databricks (Unity Catalog)

### **1. Creación de Objetos y Clasificación mediante Comentarios y Etiquetas (Tags)**

Evidencia de la creación del catálogo y esquema de gobernanza, así como
de las tablas de telemetría y registros configuradas con metadatos
descriptivos y etiquetas corporativas.

![](media/media/image.png){width="4.677736220472441in"
height="2.3649136045494314in"}

![](media/media/image2.png){width="6.260416666666667in"
height="0.8958333333333334in"}![](media/media/image3.png){width="6.260416666666667in"
height="3.0208333333333335in"}

### **2. Políticas de Retención de Delta Lake y Operación VACUUM**

Evidencia de la configuración de la retención del log de Delta Lake y de
la ejecución de la operación VACUUM para cumplir con las políticas de
minimización de datos.

![](media/media/image4.png){width="6.260416666666667in"
height="0.71875in"}![](media/media/image5.png){width="6.260416666666667in"
height="0.9166666666666666in"}![](media/media/image6.png){width="6.260416666666667in"
height="1.4791666666666667in"}![](media/media/image7.png){width="6.260416666666667in"
height="1.6875in"}

### **3. Visualización Gráfica del Linaje de Datos en Catalog Explorer**

Evidencia de la inspección visual del grafo de linaje (*See Lineage
Graph*) a nivel de tabla y columna dentro de la interfaz de Catalog
Explorer.

![](media/media/image8.png){width="4.18808508311461in"
height="1.5627176290463691in"}

![](media/media/image9.png){width="4.313101487314086in"
height="3.615087489063867in"}

![](media/media/imagea.png){width="4.073485345581802in"
height="3.1045997375328085in"}

![](media/media/imageb.png){width="4.1672484689413825in"
height="1.4168646106736658in"}

### **4. Consulta Programática de Tablas del Sistema de Linaje**

Evidencia de las consultas SQL ejecutadas sobre las tablas del sistema
(system.access.table_lineage y system.access.column_lineage) para
rastrear dependencias de manera automatizada.

![](media/media/imagec.png){width="4.219338363954506in"
height="3.3858891076115487in"}

### **5. Auditoría de Accesos a Datos mediante Registros del Sistema**

Evidencia de la consulta realizada sobre la tabla de auditoría del
sistema (system.access.audit) para fiscalizar los accesos y eventos de
seguridad sobre los objetos de datos.

**Aqui no he podido hacer nada porque no tenia los permisos suficientes
para entrar en system.access.audit**

### **6. Limpieza de Recursos (Cleanup)**

Evidencia de la correcta eliminación y purga de los objetos de prueba
creados durante el laboratorio para mantener limpio el entorno de
trabajo.

![](media/media/imaged.png){width="4.1047397200349955in"
height="2.1148786089238847in"}
