# =====================================================================
# EJERCICIO B7 - Valoraciones de clientes desde una encuesta
# =====================================================================
class Valoracion:
    def __init__(self, texto):
        # 1. Toma la parte anterior a la barra '/' (ej: "4,5/5" -> "4,5")
        parte_num = texto.split("/")[0]
        
        # 2. Cambia la coma por un punto para que Python pueda pasarlo a float (ej: "4,5" -> "4.5")
        parte_limpia = parte_num.replace(",", ".")
        
        # 3. Guarda el valor como float en el atributo privado __nota
        self.__nota = float(parte_limpia)

    def __float__(self):
        # Conversión a float: devuelve el valor numérico de la nota
        return self.__nota

    def __int__(self):
        # Conversión a int: devuelve la nota redondeada a entero
        return round(self.__nota)

    def __bool__(self):
        # Conversión a bool: devuelve False si la nota es 0 (sin valorar), True en caso contrario
        return self.__nota != 0.0

    def __str__(self):
        # Generación de estrellas:
        # Redondeamos la nota al entero más cercano para saber cuántas estrellas llenas pintar
        estrellas_llenas = round(self.__nota)
        estrellas_vacias = 5 - estrellas_llenas
        
        # Construimos la cadena visual con caracteres Unicode
        dibujo_estrellas = ("★" * estrellas_llenas) + ("☆" * estrellas_vacias)
        
        # Formato final con las estrellas y la nota entre paréntesis (ej: "★★★★☆ (4.5)")
        return f"{dibujo_estrellas} ({self.__nota})"

    def __repr__(self):
        # Representación técnica para depuración
        return f"Valoracion({self.__nota})"


# =====================================================================
# CÓDIGO DE PRUEBA (Validación oficial del ejercicio)
# =====================================================================
respuestas = ["4,5/5", "3/5", "0/5", "2,4/5", "5/5", "0/5"]
valoraciones = [Valoracion(r) for r in respuestas]

for v in valoraciones:
    print(str(v), float(v), int(v), bool(v))

validas = [v for v in valoraciones if v]
print("Respuestas válidas:", len(validas), "de", len(valoraciones))
print("Media:", round(sum([float(v) for v in validas]) / len(validas), 2))