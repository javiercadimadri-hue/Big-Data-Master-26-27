butacas_libres = {"Sala 1": 0, "Sala 2": 34, "Sala 3": 6, "Sala 4": 0, "Sala 5": 120}

estado_butacas={
    sala:"COMPLETA" if b==0 else "ULTIMAS PLAZAS" if b<10 else "DISPONIBLE" for sala, b in butacas_libres.items()
}



porcentaje_butacas={
    sala:round((150-b)/150*100,1) for sala , b in butacas_libres.items()
    if b>0
}

print(estado_butacas)
print (porcentaje_butacas)