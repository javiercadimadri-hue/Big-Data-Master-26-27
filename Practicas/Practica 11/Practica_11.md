**Practica 11**

**Ejemplo de un Data Vault en SQL Server 2025**

1\. Preparar SQL Server

![](imagenes/media/image.png)

2\. Stage: recibir los datos originales

![](imagenes/media/image2.png)

3\. Raw Vault: crear los Hubs

![](imagenes/media/image3.png)

![](imagenes/media/image4.png)

4\. Raw Vault: crear los Satellites descriptivos

![](imagenes/media/image5.png)

![](imagenes/media/image6.png)

5\. Raw Vault: crear el Link y el Satellite de ventas

![](imagenes/media/image7.png)

6\. Simular un cambio y conservar el histórico

![](imagenes/media/image8.png)

7\. Business Vault: obtener el nombre vigente

![](imagenes/media/image9.png)

8\. Data Mart: una vista sencilla para analizar ventas

![](imagenes/media/imagea.png)

9\. Comprobación final

![](imagenes/media/imageb.png)

10\. Responde a las siguientes preguntas

- **1. Hub vs Satellite:** El **Hub** almacena las claves de negocio
  únicas; el **Satellite** guarda los atributos descriptivos y su
  historia.

- **2. Link_Venta y referencias:** Conecta de forma íntegra una
  transacción relacionando las claves de los Hubs de cliente y producto.

- **3. Valor antiguo del nombre:** Se conserva intacto; el sistema
  cierra su vigencia y añade un nuevo registro con el cambio.

- **4. Business Vault y vistas:** Usa vistas para aplicar lógica sin
  duplicar datos físicamente ni ocupar espacio extra.

- **5. Vista de Data Mart vs Dimensional:** La **vista** genera el
  modelo al vuelo con consultas sin persistir datos; el **físico**
  almacena las tablas para lectura rápida.

- **6. Importancia de FechaCarga:** Registra el momento exacto de
  entrada del dato para auditoría, control cronológico y trazabilidad

Ejercicio 11:

### **1. Insertar el nuevo registro en Stage**

![](imagenes/media/imagec.png)

### **2. Carga incremental hacia el Raw Vault**

![](imagenes/media/imaged.png)

3\. Satélite de Clientes (Inserta los atributos descriptivos)

![](imagenes/media/imagee.png)

4\. Satélite de Productos (Inserta los atributos descriptivos)

![](imagenes/media/imagef.png)

5\. Link de Venta (Conecta las claves subrogadas de los Hubs)

![](imagenes/media/image10.png)

6\. Satélite de Venta (Guarda los detalles transaccionales: cantidad y
fecha)

![](imagenes/media/image11.png)
