# Laboratorio 09: Implementar y gestionar restricciones de calidad de datos en Unity Catalog

## Ejercicio 1: Configuración de la plataforma de datos (setup)

- **Captura 1:** Ejecución de las celdas iniciales de configuración.

![Captura 1](./media/image.png)

- **Captura 2:** Verificación en Catalog Explorer del catálogo `insurance_lab`, sus esquemas (bronze, silver, gold), el volumen `raw_files` y la tabla `claims_raw`.

![Captura 2](./media/image2.png)

## Ejercicio 2: Exploración de problemas de calidad de datos

- **Captura 3:** Resultado de la consulta SQL sobre `claims_raw` que muestra los registros con errores (identificadores nulos, fechas no válidas, importes negativos o con el texto `N/A` y estados incorrectos).

![Captura 3](./media/image3.png)

- **Captura 4:** Resultado de `DESCRIBE TABLE`, que confirma que las columnas `claim_date` y `claim_amount` están definidas como tipo `STRING`.

![Captura 4](./media/image4.png)

## Ejercicio 3: Validación de nulabilidad y estado

- **Captura 5:** Panel de configuración (*Settings*) del pipeline **ClearCover Claims Quality Pipeline** en modo *Triggered* y apuntando al esquema silver.

![Captura 5](./media/image5.png)

- **Captura 6:** Decoradores de calidad (`expect_or_drop`, `expect` y `expect_or_fail`) añadidos a la función `claims_validated()`.

![Captura 6](./media/image6.png)

## Ejercicio 4: Comprobación de tipos de datos

- **Captura 7:** Transformación de tipos mediante `col().cast()` para convertir la fecha y el importe, junto con las nuevas reglas de validación para fechas, importes nulos y valores negativos.

![Captura 7](./media/image7.png)

## Ejercicio 5: Gestión de schema drift con rescued data

- **Captura 8:** Configuración de Auto Loader (`cloudFiles`) en la función `claims_rescued()` con el modo `rescue` y la columna `_rescued_data`.

![Captura 8](./media/image8.png)

## Ejercicio 6: Ejecución y monitorización del pipeline

- **Captura 9:** Grafo (DAG) del pipeline ejecutado, con los nodos `claims_validated`, `claims_rescued` y `claims_summary`.

![Captura 9](./media/image9.png)

- **Captura 10:** Panel lateral de la pestaña *Data quality* con las métricas de registros aprobados, descartados y advertencias de cada regla.

![Captura 10](./media/imagea.png)

- **Captura 11:** Resultados de las consultas finales de verificación sobre las tablas `claims_validated`, `claims_summary` y `claims_rescued`.

![Captura 11](./media/imageb.png)
