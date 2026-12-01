# =====================================================================
# EJERCICIO P5: Sistema de vehículos inteligentes con herencia múltiple
# =====================================================================


# 1. CLASES BASE CON INICIALIZACIÓN COOPERATIVA (**kwargs y super)
# Cada clase base coge sus parámetros y pasa el resto al siguiente mediante **kwargs.


class Vehiculo:

  def __init__(self, matricula, modelo, **kwargs):
    self.matricula = matricula
    self.modelo = modelo
    # super().__init__(**kwargs) pasa los argumentos restantes al siguiente padre en el MRO
    super().__init__(**kwargs)

  def mostrar_informacion(self):
    print(f"Matrícula: {self.matricula}")
    print(f"Modelo: {self.modelo}")


class SistemaGPS:

  def __init__(self, latitud, longitud, **kwargs):
    self.latitud = latitud
    self.longitud = longitud
    super().__init__(**kwargs)

  def mostrar_ubicacion(self):
    print(f"Latitud: {self.latitud}")
    print(f"Longitud: {self.longitud}")


class SistemaConectividad:

  def __init__(self, direccion_ip, conectado, **kwargs):
    self.direccion_ip = direccion_ip
    self.conectado = conectado
    super().__init__(**kwargs)

  def mostrar_conexion(self):
    # Condición para mostrar "Conectado" o "Desconectado" según el booleano
    estado = "Conectado" if self.conectado else "Desconectado"
    print(f"Dirección IP: {self.direccion_ip}")
    print(f"Estado: {estado}")


class SistemaDiagnostico:

  def __init__(self, nivel_bateria, temperatura_motor, **kwargs):
    self.nivel_bateria = nivel_bateria
    self.temperatura_motor = temperatura_motor
    super().__init__(**kwargs)

  def mostrar_diagnostico(self):
    print(f"Nivel de batería: {self.nivel_bateria}%")
    print(f"Temperatura del motor: {self.temperatura_motor} °C")


# 2. CLASE HIJA CON HERENCIA MÚLTIPLE
# Hereda simultáneamente de las cuatro clases base.


class VehiculoInteligente(
    Vehiculo, SistemaGPS, SistemaConectividad, SistemaDiagnostico
):

  def __init__(self, identificador_flota, **kwargs):
    self.identificador_flota = identificador_flota
    # Inicia la cadena cooperativa enviando todos los demás parámetros hacia arriba
    super().__init__(**kwargs)

  # Parte G: Sobrescribir mostrar_informacion usando super()
  def mostrar_informacion(self):
    super().mostrar_informacion()  # Llama al método de la clase Vehiculo
    print(f"Identificador de flota: {self.identificador_flota}")

  # Método para mostrar todo el estado completo ordenado
  def mostrar_estado_completo(self):
    print("====================================")
    print("    ESTADO DEL VEHÍCULO INTELIGENTE")
    print("====================================")
    print(f"\nIdentificador: {self.identificador_flota}")
    print("\n--- INFORMACIÓN DEL VEHÍCULO ---")
    super().mostrar_informacion()
    print("\n--- SISTEMA GPS ---")
    self.mostrar_ubicacion()
    print("\n--- CONECTIVIDAD ---")
    self.mostrar_conexion()
    print("\n--- DIAGNÓSTICO ---")
    self.mostrar_diagnostico()
    print()


# 3. CREACIÓN DE OBJETOS (PASANDO TODOS LOS DATOS A LA VEZ)
# Gracias a **kwargs, el constructor distribuye cada valor a su clase correspondiente automáticamente.

vehiculo1 = VehiculoInteligente(
    identificador_flota="FLT-001",
    matricula="1234-ABC",
    modelo="Tesla Model 3",
    latitud=40.4168,
    longitud=-3.7038,
    direccion_ip="192.168.1.10",
    conectado=True,
    nivel_bateria=85,
    temperatura_motor=45,
)

vehiculo2 = VehiculoInteligente(
    identificador_flota="FLT-002",
    matricula="5678-DEF",
    modelo="Mercedes eSprinter",
    latitud=41.3874,
    longitud=2.1686,
    direccion_ip="192.168.1.11",
    conectado=False,
    nivel_bateria=42,
    temperatura_motor=65,
)


# 4. PRUEBAS Y EJECUCIÓN DE MÉTODOS

print("--- EJECUCIÓN DE MÉTODOS INDIVIDUALES PARA EL VEHÍCULO 1 ---")
vehiculo1.mostrar_informacion()
print()
vehiculo1.mostrar_ubicacion()
print()
vehiculo1.mostrar_conexion()
print()
vehiculo1.mostrar_diagnostico()
print("\n")

# Mostrar el estado completo estructurado del vehículo 1
vehiculo1.mostrar_estado_completo()


# 5. INVESTIGAR EL ORDEN DE RESOLUCIÓN DE MÉTODOS (MRO)
print("--- ORDEN DE RESOLUCIÓN DE MÉTODOS (MRO) ---")
print(VehiculoInteligente.__mro__)