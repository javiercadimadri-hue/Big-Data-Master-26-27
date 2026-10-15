import duckdb

# Esto crea el archivo físico de la base de datos en tu carpeta
con = duckdb.connect('mi_base_de_datos.duckdb')

# Creamos una tabla a partir del CSV que acabamos de descargar
print("Cargando datos locales y creando tabla...")
con.execute("""
    CREATE TABLE ventas AS 
    SELECT * FROM read_csv_auto('diamonds.csv')
""")

print("¡Base de datos creada con éxito!")
con.close()