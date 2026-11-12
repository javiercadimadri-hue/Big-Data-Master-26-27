carreras = [
    {"id": 1, "pasajero": "Raúl",    "km": 12.0, "importe": 18.5, "tarjeta": True},
    {"id": 2, "pasajero": "Sofía",   "km": 3.5,  "importe": 7.0,  "tarjeta": False},
    {"id": 3, "pasajero": "Iván",    "km": 28.0, "importe": 42.0, "tarjeta": True},
    {"id": 4, "pasajero": "Claudia", "km": 8.0,  "importe": 13.5, "tarjeta": True},
    {"id": 5, "pasajero": "Hugo",    "km": 15.0, "importe": 24.0, "tarjeta": False},
]

def crear_tarifa(precio_km):
    
    def calculo_km(kilometros):
        return round(kilometros*precio_km,2)
    return calculo_km

# Fabricamos dos funciones distintas, cada una recordando su propia tarifa
tarifa_diurna = crear_tarifa(1.10) #Aqui lo que hacemos es dejar congeladas estas funciones esperando los kilometros para la funcion calculo_km
tarifa_nocturna = crear_tarifa(1.35)

print(tarifa_diurna(10)) # Aqui las funciones que teniamos congeladas le damos el valor de los kilometros y ya ejecutan el calculo_km
print(tarifa_nocturna(10))
print([tarifa_nocturna(c["km"]) for c in carreras])