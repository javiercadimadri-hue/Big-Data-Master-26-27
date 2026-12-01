class RecursoComputacional:
    def __init__(self, id_recurso, nombre, fabricante, potencia_w, horas_uso):
        self.id_recurso = id_recurso
        self.nombre = nombre
        self.fabricante = fabricante
        self.potencia_w = potencia_w
        self.horas_uso = horas_uso

    def mostrar_informacion(self):
        print(f"Recurso: {self.id_recurso}")
        print(f"Tipo: {self.tipo}")
        print(f"Fabricante: {self.fabricante}")
        
     
        if self.tipo == "Ordenador":
            print(f"Procesador: {self.procesador}")
            print(f"RAM: {self.ram_gb} GB")
            print(f"Sistema operativo: {self.sistema_operativo}")
        elif self.tipo == "Servidor":
            print(f"Número de CPU: {self.num_cpu}")
            print(f"RAM: {self.ram_gb} GB")
            print(f"Almacenamiento: {self.almacenamiento_tb} TB")
        elif self.tipo == "Dispositivo Edge":
            print(f"Modelo GPU: {self.modelo_gpu}")
            print(f"Memoria GPU: {self.memoria_gpu_gb} GB")
            print(f"Tipo de inferencia: {self.tipo_inferencia}")

    def calcular_consumo(self):
        return (self.potencia_w * self.horas_uso) / 1000


class Ordenador(RecursoComputacional):
    tipo = "Ordenador"
    procesador = ""
    ram_gb = 0
    sistema_operativo = ""


class Servidor(RecursoComputacional):
    tipo = "Servidor"
    num_cpu = 0
    ram_gb = 0
    almacenamiento_tb = 0


class DispositivoEdge(RecursoComputacional):
    tipo = "Dispositivo Edge"
    modelo_gpu = ""
    memoria_gpu_gb = 0
    tipo_inferencia = ""

pc1 = Ordenador("PC-01", "Estación IA 1", "Dell", 250, 50)
pc1.procesador = "Intel Core i7"
pc1.ram_gb = 32
pc1.sistema_operativo = "Windows 11"

pc2 = Ordenador("PC-02", "Estación IA 2", "HP", 200, 40)
pc2.procesador = "AMD Ryzen 7"
pc2.ram_gb = 64
pc2.sistema_operativo = "Ubuntu 22.04"

# Servidores
srv1 = Servidor("SRV-01", "Nodo Clúster 1", "HPE", 600, 70)
srv1.num_cpu = 2
srv1.ram_gb = 128
srv1.almacenamiento_tb = 4

srv2 = Servidor("SRV-02", "Nodo Clúster 2", "Dell", 800, 55)
srv2.num_cpu = 4
srv2.ram_gb = 256
srv2.almacenamiento_tb = 8

# Dispositivos Edge
edge1 = DispositivoEdge("EDGE-01", "Jetson Nano 1", "NVIDIA", 15, 100)
edge1.modelo_gpu = "NVIDIA Maxwell"
edge1.memoria_gpu_gb = 4
edge1.tipo_inferencia = "Tiempo real"

edge2 = DispositivoEdge("EDGE-02", "Jetson Orin", "NVIDIA", 30, 80)
edge2.modelo_gpu = "NVIDIA Ampere"
edge2.memoria_gpu_gb = 32
edge2.tipo_inferencia = "Edge Cloud"

# 2. Guardar todos los objetos en una lista recursos
recursos = [pc1, pc2, srv1, srv2, edge1, edge2]

print("========== LABORATORIO BIG DATA ==========")
consumo_total = 0
max_consumo = -1
dispositivo_mayor_consumo = None

cont_ordenadores = 0
cont_servidores = 0
cont_edge = 0

# 3, 4 y 5. Recorrer la lista, mostrar info, calcular consumo individual y total
for recurso in recursos:
    print()
    recurso.mostrar_informacion()
    consumo_actual = recurso.calcular_consumo()
    print(f"Consumo acumulado: {consumo_actual:.1f} kWh")
    
    consumo_total += consumo_actual
    
    # 7. Identificar qué dispositivo tiene el mayor consumo eléctrico
    if consumo_actual > max_consumo:
        max_consumo = consumo_actual
        dispositivo_mayor_consumo = recurso.id_recurso

    # 6. Utilizar isinstance() para contar cuántos objetos hay de cada subclase
    if isinstance(recurso, Ordenador):
        cont_ordenadores += 1
    elif isinstance(recurso, Servidor):
        cont_servidores += 1
    elif isinstance(recurso, DispositivoEdge):
        cont_edge += 1

print("\n========== RESUMEN DEL LABORATORIO ==========")
print(f"Ordenadores: {cont_ordenadores}")
print(f"Servidores: {cont_servidores}")
print(f"Dispositivos Edge: {cont_edge}")
print(f"\nConsumo total: {consumo_total:.1f} kWh")
print(f"Dispositivo de mayor consumo: {dispositivo_mayor_consumo}")