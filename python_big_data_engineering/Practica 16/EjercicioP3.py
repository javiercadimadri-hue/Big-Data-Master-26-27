class RecursoComputacional:

  def __init__(self, id_recurso, nombre, fabricante, potencia_w, horas_uso):
    self.id_recurso = id_recurso
    self.nombre = nombre
    self.fabricante = fabricante
    self.potencia_w = potencia_w
    self.horas_uso = horas_uso

  def mostrar_informacion(self):
    print(f"Recurso: {self.id_recurso}")
    print(f"Nombre: {self.nombre}")
    print(f"Fabricante: {self.fabricante}")
    print(f"Potencia: {self.potencia_w} W")
    print(f"Horas de uso: {self.horas_uso} h")

  def calcular_consumo(self):
    return (self.potencia_w * self.horas_uso) / 1000


class Ordenador(RecursoComputacional):
  procesador = ""
  ram_gb = 0
  sistema_operativo = ""

  def mostrar_informacion(self):
    print("Tipo: Ordenador")
    RecursoComputacional.mostrar_informacion(self)
    print(f"Procesador: {self.procesador}")
    print(f"RAM: {self.ram_gb} GB")
    print(f"Sistema operativo: {self.sistema_operativo}")
    print(f"Consumo acumulado: {self.calcular_consumo():.1f} kWh")


class Servidor(RecursoComputacional):
  num_cpu = 0
  ram_gb = 0
  almacenamiento_tb = 0

  def mostrar_informacion(self):
    print("Tipo: Servidor")
    RecursoComputacional.mostrar_informacion(self)
    print(f"Número de CPU: {self.num_cpu}")
    print(f"RAM: {self.ram_gb} GB")
    print(f"Almacenamiento: {self.almacenamiento_tb} TB")
    print(f"Consumo acumulado: {self.calcular_consumo():.1f} kWh")


class DispositivoEdge(RecursoComputacional):
  modelo_gpu = ""
  memoria_gpu_gb = 0
  tipo_inferencia = ""

  def mostrar_informacion(self):
    print("Tipo: Dispositivo Edge")
    RecursoComputacional.mostrar_informacion(self)
    print(f"Modelo GPU: {self.modelo_gpu}")
    print(f"Memoria GPU: {self.memoria_gpu_gb} GB")
    print(f"Tipo de inferencia: {self.tipo_inferencia}")
    print(f"Consumo acumulado: {self.calcular_consumo():.1f} kWh")


# --- 1. Creación de al menos dos objetos de cada subclase ---

pc1 = Ordenador("PC-01", "Estación IA 1", "Dell", 250, 50)
pc1.procesador = "Intel Core i7"
pc1.ram_gb = 32
pc1.sistema_operativo = "Windows 11"

pc2 = Ordenador("PC-02", "Estación IA 2", "HP", 200, 40)
pc2.procesador = "AMD Ryzen 9"
pc2.ram_gb = 64
pc2.sistema_operativo = "Ubuntu"

srv1 = Servidor("SRV-01", "Servidor Cloud 1", "HPE", 2, 128, 4)
srv1.num_cpu = 2
srv1.ram_gb = 128
srv1.almacenamiento_tb = 4

srv2 = Servidor("SRV-02", "Servidor Cloud 2", "Dell", 4, 256, 8)
srv2.num_cpu = 4
srv2.ram_gb = 256
srv2.almacenamiento_tb = 8

edge1 = DispositivoEdge("EDGE-01", "Jetson Nano 1", "Nvidia", 15, 100)
edge1.modelo_gpu = "Jetson Orin"
edge1.memoria_gpu_gb = 8
edge1.tipo_inferencia = "Computer Vision"

edge2 = DispositivoEdge("EDGE-02", "Jetson Nano 2", "Nvidia", 20, 150)
edge2.modelo_gpu = "Tesla T4"
edge2.memoria_gpu_gb = 16
edge2.tipo_inferencia = "NLP"


# --- 2. Guardar todos los objetos en una lista llamada recursos ---
recursos = [pc1, pc2, srv1, srv2, edge1, edge2]


# --- 3, 4 y 5. Recorrer lista, mostrar información y calcular consumos ---
print("========== LABORATORIO BIG DATA ==========\n")

consumo_total = 0
mayor_consumo = -1
dispositivo_mayor = None

for rec in recursos:
  rec.mostrar_informacion()

  # Acumular consumo total
  consumo_actual = rec.calcular_consumo()
  consumo_total += consumo_actual

  # Identificar dispositivo de mayor consumo
  if consumo_actual > mayor_consumo:
    mayor_consumo = consumo_actual
    dispositivo_mayor = rec.id_recurso

  print()


# --- 6. Utilizar isinstance() para contar cuántos objetos hay de cada subclase ---
contador_ordenadores = 0
contador_servidores = 0
contador_edge = 0

for rec in recursos:
  if isinstance(rec, Ordenador):
    contador_ordenadores += 1
  elif isinstance(rec, Servidor):
    contador_servidores += 1
  elif isinstance(rec, DispositivoEdge):
    contador_edge += 1


# --- Resumen final ---
print("========== RESUMEN DEL LABORATORIO ==========\n")
print(f"Ordenadores: {contador_ordenadores}")
print(f"Servidores: {contador_servidores}")
print(f"Dispositivos Edge: {contador_edge}\n")
print(f"Consumo total: {consumo_total:.1f} kWh")
print(f"Dispositivo de mayor consumo: {dispositivo_mayor}")