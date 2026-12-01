# DP-800 Lab 06 – Optimize database performance

## 1. Preparación del entorno

1. Creamos el servidor de la base de datos en Azure.

   ![Creación del servidor](./imagenes/media/image.png)

2. Creamos la base de datos.

   ![Creación de la base de datos](./imagenes/media/image2.png)

3. Nos conectamos a la base de datos y creamos las tablas.

   ![Creación de las tablas](./imagenes/media/image3.png)

4. Verificamos que todo se ha creado correctamente.

   ![Verificación](./imagenes/media/image4.png)

## 2. Query Store

1. Activamos Query Store.

   ![Activación de Query Store](./imagenes/media/image5.png)

2. Verificamos que Query Store está activo.

   ![Query Store activo](./imagenes/media/image6.png)

## 3. Planes de ejecución e índices

1. Activamos la opción *Incluir plan de ejecución real* y ejecutamos la siguiente consulta para ver el plan de ejecución.

   ![Plan de ejecución inicial](./imagenes/media/image7.png)

2. Creamos el siguiente índice.

   ![Creación del índice](./imagenes/media/image8.png)

3. Ejecutamos de nuevo la consulta para ver la diferencia después de crear el índice.

   ![Plan de ejecución con índice](./imagenes/media/image9.png)

4. Ejecutamos la siguiente consulta.

   ![Consulta](./imagenes/media/imagea.png)

5. Ejecutamos la siguiente consulta.

   ![Consulta](./imagenes/media/imageb.png)

6. Revisamos la siguiente salida.

   ![Salida](./imagenes/media/imagec.png)

7. Limpiamos Query Store.

   ![Limpieza de Query Store](./imagenes/media/imaged.png)

8. Eliminamos el índice.

   ![Eliminación del índice](./imagenes/media/imagee.png)

9. Creamos un índice no agrupado (*nonclustered index*).

   ![Índice no agrupado](./imagenes/media/imagef.png)

10. Insertamos 50 000 filas.

    ![Inserción de 50 000 filas](./imagenes/media/image10.png)

11. Actualizamos las estadísticas para que el optimizador disponga de información actualizada.

    ![Actualización de estadísticas](./imagenes/media/image11.png)

## 4. Procedimientos almacenados y regresiones de rendimiento

1. Creamos un procedimiento almacenado que encapsula la consulta de pedidos de los clientes.

   ![Procedimiento almacenado](./imagenes/media/image12.png)

2. Limpiamos la caché de planes de los procedimientos almacenados.

   ![Limpieza de la caché](./imagenes/media/image13.png)

3. Ejecutamos lo siguiente.

   ![Ejecución](./imagenes/media/image14.png)

4. Medimos cuánto tarda la siguiente consulta.

   ![Tiempo de la consulta](./imagenes/media/image15.png)

5. Ejecutamos lo siguiente.

   ![Ejecución](./imagenes/media/image16.png)

6. Consultamos cuáles han sido las consultas que más recursos han consumido.

   ![Consultas con mayor consumo](./imagenes/media/image17.png)

7. Para la siguiente consulta, forzamos el plan de ejecución.

   ![Forzar plan](./imagenes/media/image18.png)

   ![Forzar plan](./imagenes/media/image19.png)

   ![Forzar plan](./imagenes/media/image1a.png)

   Comprobamos que todo funciona correctamente.

8. Restauramos el índice y eliminamos el procedimiento almacenado.

   ![Restaurar índice y eliminar procedimiento](./imagenes/media/image1b.png)

## 5. Query Store hints

1. Aplicamos un Query Store hint.

   ![Query Store hint](./imagenes/media/image1c.png)

2. Ejecutamos la siguiente consulta.

   ![Consulta](./imagenes/media/image1d.png)

3. Ejecutamos lo siguiente.

   ![Ejecución](./imagenes/media/image1e.png)

   ![Resultado](./imagenes/media/image1f.png)

## 6. Bloqueos

1. Ejecutamos lo siguiente en tres ventanas distintas.

   ![Consultas en tres ventanas](./imagenes/media/image20.png)

2. Esta consulta debe quedarse en espera (bloqueada).

   ![Consulta bloqueada](./imagenes/media/image21.png)

   ![Consulta bloqueada](./imagenes/media/image22.png)

   ![Consulta bloqueada](./imagenes/media/image23.png)

3. En la primera ventana ejecutamos lo siguiente:

   ![Primera ventana](./imagenes/media/image24.png)

## 7. Limpieza

Eliminamos todos los recursos creados.

![Limpieza](./imagenes/media/image25.png)

![Limpieza](./imagenes/media/image26.png)
