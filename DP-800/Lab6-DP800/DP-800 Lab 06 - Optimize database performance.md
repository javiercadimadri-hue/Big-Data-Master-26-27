**DP-800 Lab 06 - Optimize database performance**

-Creo el server de la database en azure

![](./imagenes/media/image.png)

-Creo la base de datos

![](./imagenes/media/image2.png)

-Nos conectamos a la base de datos y creamos las tablas

![](./imagenes/media/image3.png)

-Verificamos que se haya creado todo bien

![](./imagenes/media/image4.png)

-Activamos el query store:

![](./imagenes/media/image5.png)

-Verificamos que el query store esta activo

![](./imagenes/media/image6.png)

-Le damos a incluir plan de ejecucion y ejecutamos la siguiene query
para ver el plan de ejecucion

![](./imagenes/media/image7.png)

-Creamos el siguiente indice

![](./imagenes/media/image8.png)

-Ejecutamos de nuevo la query para ver la diferencia después de crear el
indice

![](./imagenes/media/image9.png)

-Ejecutamos la siguiente consulta

![](./imagenes/media/imagea.png)

-Ejecutamos la siguiente consulta

![](./imagenes/media/imageb.png)

-Ejecutamos la siguiente salida

![](./imagenes/media/imagec.png)

-Hacemos clear del query store

![](./imagenes/media/imaged.png)

-Eliminamos el index

![](./imagenes/media/imagee.png)

-Creamos un nonclustered index

![](./imagenes/media/imagef.png)

-Insertamos 50000 rows

![](./imagenes/media/image10.png)

-Actualizamos las estadisticas para actualizar el optimizador

![](./imagenes/media/image11.png)

\- 5. Crea un procedimiento almacenado que envuelva la consulta de
pedidos de los clientes.

![](./imagenes/media/image12.png)

-Limpiamos la cache de los procedimientos almacenados

![](./imagenes/media/image13.png)

-Ejecutamos lo siguiente

![](./imagenes/media/image14.png)

-Miramos cuanto tarda la siguiente consulta

![](./imagenes/media/image15.png)

-Ejecutamos lo sigueitne

![](./imagenes/media/image16.png)

-Vemos cuales han sido las consultas que mas recursos han consumido

![](./imagenes/media/image17.png)

-Para la siguiente consulta tenemosuqe forzar el plan

![](./imagenes/media/image18.png)

![](./imagenes/media/image19.png)

![](./imagenes/media/image1a.png)

Comprobamos que todo funciona correctamente

-Volvemos a dejar el index y dropeamos el procedure

![](./imagenes/media/image1b.png)

-Aplicamos un Query Store hint

![](./imagenes/media/image1c.png)

-Ejecutamos la siguiente consulta

![](./imagenes/media/image1d.png)

-Ejecutamos lo siguiente

![](./imagenes/media/image1e.png)

![](./imagenes/media/image1f.png)

-Ejecutamos lo siguiente en 3 ventanas distintas

![](./imagenes/media/image20.png)

-Esta se tiene que quedar asi

![](./imagenes/media/image21.png)

![](./imagenes/media/image22.png)

![](./imagenes/media/image23.png)

-En la primera ventana hacemos lo siguiente:

![](./imagenes/media/image24.png)

-Eliminamos todo

![](./imagenes/media/image25.png)

![](./imagenes/media/image26.png)
