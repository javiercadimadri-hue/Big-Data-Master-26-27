class ArchivoDatos:

  def __init__(self, nombre, tamaño):
    self.nombre = nombre
    self.tamaño = tamaño

  def mostrar_informacion(self):
    print("Nombre:", self.nombre)
    print("Tamaño:", self.tamaño, "MB")

  def procesar(self):
    print("Procesamiento genérico de datos")


class ArchivoCSV(ArchivoDatos):

  def procesar(self):
    print(f"Procesando archivo CSV: {self.nombre}")
    print("Leyendo registros separados por comas...")


class ArchivoJSON(ArchivoDatos):

  def procesar(self):
    print(f"Procesando archivo JSON: {self.nombre}")
    print("Extrayendo propiedades de los objetos JSON...")


class ArchivoTXT(ArchivoDatos):

  def procesar(self):
    print(f"Procesando archivo TXT: {self.nombre}")
    print("Leyendo líneas y realizando limpieza básica...")


# --- NUEVA CLASE PARA XML (Parte F) ---
class ArchivoXML(ArchivoDatos):

  def procesar(self):
    print(f"Procesando archivo XML: {self.nombre}")
    print("Analizando etiquetas y atributos XML...")


# Creación de los objetos (incluyendo el nuevo XML)
archivo1 = ArchivoCSV("ventas.csv", 15)
archivo2 = ArchivoJSON("sensores.json", 8)
archivo3 = ArchivoTXT("logs.txt", 25)
archivo4 = ArchivoXML("configuracion.xml", 10)  # Objeto XML nuevo


# Función de procesamiento (¡No se modifica nada en ella!)
def ejecutar_procesamiento(archivo):
  archivo.mostrar_informacion()
  archivo.procesar()


# Añadimos el nuevo objeto a la lista
archivos = [archivo1, archivo2, archivo3, archivo4]

# Recorremos la lista para procesar todos (incluido el XML)
for a in archivos:
  ejecutar_procesamiento(a)
  print()  # Línea en blanco para separar