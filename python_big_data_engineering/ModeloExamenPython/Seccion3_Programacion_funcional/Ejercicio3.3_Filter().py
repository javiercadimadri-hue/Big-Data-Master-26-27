carreras = [
    {"id": 1, "pasajero": "Raúl",    "km": 12.0, "importe": 18.5, "tarjeta": True},
    {"id": 2, "pasajero": "Sofía",   "km": 3.5,  "importe": 7.0,  "tarjeta": False},
    {"id": 3, "pasajero": "Iván",    "km": 28.0, "importe": 42.0, "tarjeta": True},
    {"id": 4, "pasajero": "Claudia", "km": 8.0,  "importe": 13.5, "tarjeta": True},
    {"id": 5, "pasajero": "Hugo",    "km": 15.0, "importe": 24.0, "tarjeta": False},
]

efectivo=list(filter(lambda c: c["tarjeta"]==False,carreras))
nombres=list(map(lambda c:c["pasajero"],efectivo))
print (nombres)

tarjeta=list(filter(lambda c: c["tarjeta"]==True and c["km"]>10,carreras))
ids=list(map(lambda c:c["id"],tarjeta))
print(ids)