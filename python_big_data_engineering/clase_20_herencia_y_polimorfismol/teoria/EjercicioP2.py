class DispositivoIoT:

  def __init__(self, device_id, nombre, ubicacion, valor, unidad):
    self.device_id = device_id
    self.nombre = nombre
    self.ubicacion = ubicacion
    self.valor = valor
    self.unidad = unidad

  def mostrar_informacion(self):
    print("ID:", self.device_id)
    print("Nombre:", self.nombre)
    print("Ubicación:", self.ubicacion)
    print("Valor:", self.valor, self.unidad)


class SensorHumedad(DispositivoIoT):
  profundidad = None
  calibracion = ""

  def mostrar_informacion(self):
    DispositivoIoT.mostrar_informacion(self)
    print("Profundidad:", self.profundidad)
    print("Calibración:", self.calibracion)


class SensorTemperatura(DispositivoIoT):
  altitud = None
  precision = None

  def mostrar_informacion(self):
    DispositivoIoT.mostrar_informacion(self)
    print("Altitud:", self.altitud)
    print("Precisión:", self.precision)


class Anemometro(DispositivoIoT):
  orientacion = ""
  velocidad_maxima = None

  def mostrar_informacion(self):
    DispositivoIoT.mostrar_informacion(self)
    print("Orientación:", self.orientacion)
    print("Velocidad máxima:", self.velocidad_maxima)


class TanqueAgua(DispositivoIoT):
  capacidad = None
  nivel_bateria = None

  def mostrar_informacion(self):
    DispositivoIoT.mostrar_informacion(self)
    print("Capacidad:", self.capacidad)
    print("Nivel de batería:", self.nivel_bateria)


# --- Creación de objetos ---

sensor1 = SensorHumedad("DEV001", "Sensor de suelo", "Parcela A", 45, "%")
sensor1.profundidad = 30
sensor1.calibracion = "Automática"

sensor2 = SensorTemperatura("DEV002", "Sensor ambiental", "Parcela B", 26, "°C")
sensor2.altitud = 650
sensor2.precision = 0.5

sensor3 = Anemometro("DEV003", "Anemómetro", "Parcela C", 18, "km/h")
sensor3.orientacion = "Norte"
sensor3.velocidad_maxima = 80

sensor4 = TanqueAgua("DEV004", "Tanque principal", "Parcela A", 75, "%")
sensor4.capacidad = 5000
sensor4.nivel_bateria = 90


# --- Lista y recorrido ---

dispositivos = [sensor1, sensor2, sensor3, sensor4]

for dispositivo in dispositivos:
  dispositivo.mostrar_informacion()
  print("-" * 40)