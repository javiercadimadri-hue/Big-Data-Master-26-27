def es_palindromo(texto):
    # 1. Caso base: si tiene 0 o 1 carácter, ya es palíndromo
    if len(texto) <= 1:
        return True
    # 2. Caso recursivo: comparamos extremos y recortamos ambos lados
    if texto[0]==texto[-1]:
       return es_palindromo(texto[1:-1])
    else:
        return False


print(es_palindromo("reconocer"))  # True
print(es_palindromo("radar"))      # True
print(es_palindromo("python"))     # False