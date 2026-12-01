valoraciones = [4, 7, 5, 9, 3]

resultado_1 = [v for v in valoraciones if v >= 5] #Esto metera todos los numeros mayores o igual a 5
resultado_2 = ["POSITIVA" if v >= 5 else "NEGATIVA" for v in valoraciones] #Esto pondra positiva si es mayor o igual a 5 si no negativa

print(resultado_1) #7,5,9
print(resultado_2) #Negativa ,#Positiva, Positiva,positiva,negativa