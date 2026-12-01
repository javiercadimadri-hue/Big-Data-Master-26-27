class DispositivoIoT:
    def __init__(self, device_id, nombre, ubicacion, valor, unidad):
        self.device_id = device_id
        self.nombre = nombre
        self.ubicacion = ubicacion
        self.valor = valor
        self.unidad = unidad

    # Bien alineado al nivel de la clase (al mismo nivel que __init__)
    def mostrar_informacion(self):
        print("ID:", self.device_id)
        print("Nombre:", self.nombre)
        print("Ubicación:", self.ubicacion)
        print("Tipo:", self.tipo)
        print("Valor:", self.valor, self.unidad)
        
        if self.tipo == "HUMEDAD":
            print("Profundidad:", self.profundidad)
            print("Calibración:", self.calibracion)
        
        elif self.tipo == "TEMPERATURA":
            print("Altitud:", self.altitud)
            print("Precisión:", self.precision)
        
        elif self.tipo == "VIENTO":
            print("Orientación:", self.orientacion)
            print("Velocidad máxima:", self.velocidad_maxima)
        
        elif self.tipo == "TANQUE":
            print("Capacidad:", self.capacidad)
            print("Nivel de batería:", self.nivel_bateria)


class SensorViento(DispositivoIoT):
    orientacion = ""
    velocidad_maxima = ""
    tipo = "VIENTO"


class SensorHumedad(DispositivoIoT):
    profundidad = None
    calibracion = None
    tipo = "HUMEDAD"


class SensorTemperatura(DispositivoIoT):
    altitud = ""
    precision = None
    tipo = "TEMPERATURA"


class SensorTanque(DispositivoIoT):
    capacidad = None
    nivel_bateria = None
    tipo = "TANQUE"  # Corregido aquí (antes ponía TEMPERATURA por error)


# 1. Creamos los objetos pasando solo los 5 parámetros que acepta el __init__ base
sensor1 = SensorHumedad("DEV001", "Sensor de suelo", "Parcela A", 45, "%")
sensor1.profundidad = 30
sensor1.calibracion = "Automática"

sensor2 = SensorTemperatura("DEV002", "Sensor ambiental", "Parcela B", 26, "°C")
sensor2.altitud = 650
sensor2.precision = 0.5

sensor3 = SensorViento("DEV003", "Anemómetro", "Parcela C", 18, "km/h")
sensor3.orientacion = "Norte"
sensor3.velocidad_maxima = 80

sensor4 = SensorTanque("DEV004", "Tanque principal", "Parcela A", 75, "%")
sensor4.capacidad = 5000
sensor4.nivel_bateria = 90


dispositivos = [sensor1, sensor2, sensor3, sensor4]

for dispositivo in dispositivos:
    dispositivo.mostrar_informacion()
    print("-" * 40)