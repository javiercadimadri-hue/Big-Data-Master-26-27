from functools import reduce

carreras = [
    {"id": 1, "pasajero": "Raúl",    "km": 12.0, "importe": 18.5, "tarjeta": True},
    {"id": 2, "pasajero": "Sofía",   "km": 3.5,  "importe": 7.0,  "tarjeta": False},
    {"id": 3, "pasajero": "Iván",    "km": 28.0, "importe": 42.0, "tarjeta": True},
    {"id": 4, "pasajero": "Claudia", "km": 8.0,  "importe": 13.5, "tarjeta": True},
    {"id": 5, "pasajero": "Hugo",    "km": 15.0, "importe": 24.0, "tarjeta": False},
]

recaudacion_dia=reduce(lambda acumulador,c:acumulador+c["importe"]
                            ,carreras
                            ,0) #Aqui es importante es importante no poner list porque lo que devuelve no es una lista

print (recaudacion_dia)

carrera_mas_larga = reduce(lambda a, b: a if a["km"] > b["km"] else b, carreras)# Aqui lko que hace es como un rey de 
                                                                                #la pista en el cual siempre elije el mas grande hasta que se acaba
print(f"Carrera más larga: {carrera_mas_larga['pasajero']}")

carreras_tarjeta=list(filter(lambda c:c["tarjeta"]==True,carreras))

km_tarjeta=reduce(lambda acumulador,c:acumulador+c["km"],carreras_tarjeta,0)
print(km_tarjeta)