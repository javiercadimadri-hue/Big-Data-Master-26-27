cestas = [["pan", "leche"], ["huevos"], [], ["leche", "café", "pan"]]

cestasunidas=[a for b in cestas for a in b] # b in cestas coge cada una de las cestas y luego en el a in b transformamos todas las cestas en una

print(cestasunidas)

conteo={producto: cestasunidas.count(producto) for producto in cestasunidas}
print(conteo)