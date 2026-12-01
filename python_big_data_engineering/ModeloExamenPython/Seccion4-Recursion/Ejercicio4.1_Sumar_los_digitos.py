def suma_digitos(n):

    if n<10:
        return n
    #2. Caso recursiovo: ultima cifra + suma del resto del numero
    n1=n % 10
    return n1+ suma_digitos(n//10) #El /10 lo que hace es quitar una cifra entonces siempre quitara una cifra cada run incluida esta

print(suma_digitos(4528)) 
print(suma_digitos(7))