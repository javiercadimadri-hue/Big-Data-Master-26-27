# Laboratorio 04: Secure Unity Catalog Objects

**Entorno:** Azure Databricks (NorthMart Retail)

## 1. Configuración del grupo y permisos a nivel de esquema

Evidencia de la creación del grupo `retail-analysts` en el panel de identidades de Databricks, la asignación de usuarios y la ejecución de comandos SQL (`GRANT`) para autorizar el acceso al catálogo y al esquema del laboratorio.

![Creación del grupo retail-analysts](media/media/image.png)

![Asignación de usuarios al grupo](media/media/image2.png)

![Comandos GRANT](media/media/image3.png)

![Comprobación de permisos](media/media/image4.png)

## 2. Función de filtrado de filas por región (Row Filter)

Evidencia de la creación de la función de filtrado a nivel de fila y de su aplicación sobre la tabla de clientes para restringir los datos visibles según la región del analista.

![Creación de la función de filtrado](media/media/image5.png)

![Aplicación del filtro a la tabla de clientes](media/media/image6.png)

![Resultado del filtrado por región](media/media/image7.png)

## 3. Enmascaramiento de datos PII en columnas (Column Masking)

Evidencia de la regla de enmascaramiento dinámico sobre la columna `email` para proteger la información de identificación personal (PII) durante las consultas analíticas.

![Creación de la función de enmascaramiento](media/media/image8.png)

![Aplicación de la máscara a la columna email](media/media/image9.png)

![Resultado con la columna enmascarada](media/media/imagea.png)

![Comprobación del enmascaramiento](media/media/imageb.png)

## 4. Configuración de Azure Key Vault y creación del secreto

Evidencia del despliegue de Azure Key Vault (`kv-northmart-...`), la configuración de las políticas de acceso para el usuario y la creación del secreto `loyalty-api-key`.

> **Nota:** no he podido completar esta parte porque no tenía disponibles los Secret Scopes.
