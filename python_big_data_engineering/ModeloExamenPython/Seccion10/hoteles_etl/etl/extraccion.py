def leer_lineas(texto):
    lineas = [linea for linea in texto.strip().split("\n") if linea.strip()]
    return lineas[1:]