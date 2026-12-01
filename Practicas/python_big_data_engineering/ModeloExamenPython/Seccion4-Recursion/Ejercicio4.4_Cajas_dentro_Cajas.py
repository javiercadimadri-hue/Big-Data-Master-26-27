envio = [2, [3, 1], [[4, 5], 2], [], 6]

def peso_total(envio):
    suma=0
    for a in envio:
        if isinstance(a, list):
           suma+= peso_total(a)
        else:
            suma+=a
    return suma

def contar_articulos(caja):
    contador=0
    for a in caja:
        if isinstance(a,list):
            contador+=contar_articulos(a)
        else:
            contador+=1
    return contador

print(f"Peso total: {peso_total(envio)} kg")
print(f"Número de artículos: {contar_articulos(envio)}")