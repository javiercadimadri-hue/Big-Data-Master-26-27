ciudades = ["Madrid", " madrid", "SEVILLA", "Valencia ", "sevilla", "Bilbao", "MADRID"]

ciudadesCorregidas={c.strip().capitalize() for c in ciudades}

print(ciudadesCorregidas)

print("Ciudades unicas : ",len(ciudadesCorregidas))