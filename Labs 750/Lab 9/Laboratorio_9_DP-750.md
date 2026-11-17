# **Laboratorio 09: Implementar y Gestionar Restricciones de Calidad de Datos en Unity Catalog**

**Ejercicio 1: Configuración de la Plataforma de Datos (Setup)**

- **Captura 1:**

<img src="./media/image.png" style="width:6.26042in;height:3.08333in" />

- **Captura 2:** Verificación en Catalog Explorer del catálogo
  insurance_lab, sus esquemas (bronze, silver, gold), el volumen
  raw_files y la tabla claims_raw.

<img src="./media/image2.png" style="width:6.26042in;height:1.125in" />

**Ejercicio 2: Exploración de Problemas de Calidad de Datos**

- **Captura 3:** Resultado de la consulta SQL sobre claims_raw mostrando
  los registros con errores (identificadores nulos, fechas inválidas,
  importes negativos o texto N/A y estados incorrectos).

<img src="./media/image3.png"
style="width:6.26042in;height:1.92708in" />

- **Captura 4:** Resultado de DESCRIBE TABLE confirmando que las
  columnas claim_date y claim_amount están definidas como tipo STRING.

<img src="./media/image4.png"
style="width:6.26042in;height:1.71875in" />

**Ejercicio 3: Validación de Nulabilidad y Estado**

- **Captura 5:** Panel de configuración (*Settings*) del pipeline
  **ClearCover Claims Quality Pipeline** en modo *Triggered* y apuntando
  al esquema silver.

- <img src="./media/image5.png"
  style="width:2.42708in;height:6.01042in" />

- **Captura 6:** Decoradores de calidad (expect_or_drop, expect y
  expect_or_fail) añadidos a la función
  claims_validated().<img src="./media/image6.png"
  style="width:6.01042in;height:3.09375in" />

**Ejercicio 4: Comprobación de Tipos de Datos**

- **Captura 7:** Transformación de tipos mediante col().cast() para
  convertir fecha e importe, junto con las nuevas reglas de validación
  para fechas, importes nulos y valores negativos.

<img src="./media/image7.png"
style="width:6.26042in;height:3.91667in" />

**Ejercicio 5: Gestión de Schema Drift con Rescued Data**

- **Captura 8:** Configuración de Auto Loader (cloudFiles) en la función
  claims_rescued() con el modo rescue y la columna \_rescued_data.

<img src="./media/image8.png"
style="width:6.26042in;height:3.84375in" />

**Ejercicio 6: Ejecución y Monitorización del Pipeline**

- **Captura 9:** Grafo (DAG) del pipeline ejecutado mostrando los nodos
  claims_validated, claims_rescued y claims_summary.

<img src="./media/image9.png"
style="width:6.26042in;height:2.41667in" />

- **Captura 10:** Panel lateral de la pestaña *Data quality* detallando
  las métricas de registros aprobados, descartados y advertencias de
  cada regla.

<img src="./media/imagea.png"
style="width:6.26042in;height:3.51042in" />

- **Captura 11:** Resultados de las consultas finales de verificación
  sobre las tablas claims_validated, claims_summary y claims_rescued.

<img src="./media/imageb.png"
style="width:6.26042in;height:2.59375in" />
