pesos = [0.5, 3.2, 12.0, 1.1, 25.4, 7.8]
clasificacionPesos=["LIGERO" if p < 5.0 else "PESADO" for p in pesos]

print (clasificacionPesos)
print ("Paquetes pesados:",clasificacionPesos.count("PESADO"))