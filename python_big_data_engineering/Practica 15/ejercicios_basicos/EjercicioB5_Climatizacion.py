# =====================================================================
# EJERCICIO B5 - Climatización de un centro de datos
# =====================================================================
class Climatizador:
    # --- ATRIBUTOS DE CLASE ---
    TEMP_MIN = 18
    TEMP_MAX = 27

    def __init__(self, sala, consigna):
        self.sala = sala  # Atributo público
        
        # La consigna se guarda en el atributo privado __consigna, ya limitada al rango permitido
        self.__consigna = self.__limitar(consigna)
        
        # Atributo de uso interno __historial: una lista que arranca con la consigna inicial
        self.__historial = [self.__consigna]

    def __limitar(self, valor):
        # Método interno de apoyo: ajusta el valor al rango permitido [TEMP_MIN, TEMP_MAX]
        if valor < Climatizador.TEMP_MIN:
            return Climatizador.TEMP_MIN
        elif valor > Climatizador.TEMP_MAX:
            return Climatizador.TEMP_MAX
        return valor

    def ajustar(self, grados):
        # Suma (o resta si es negativo) los grados, limita el resultado, lo añade al historial y devuelve el nuevo valor
        nueva_consigna = self.__consigna + grados
        self.__consigna = self.__limitar(nueva_consigna)
        self.__historial.append(self.__consigna)
        return self.__consigna

    def consigna(self):
        # Devuelve el valor actual de la consigna
        return self.__consigna

    def __str__(self):
        # Los cambios son las entradas totales del historial menos la consigna inicial (-1)
        cambios = len(self.__historial) - 1
        return f"Sala {self.sala} · {self.__consigna} °C · {cambios} cambios"


# =====================================================================
# CÓDIGO DE PRUEBA (Validación oficial del ejercicio)
# =====================================================================
sala_a = Climatizador("A", 22)
sala_b = Climatizador("B", 35)

print(sala_a.ajustar(-3), sala_a.ajustar(-6), sala_a.ajustar(6))
print(sala_a)
print(sala_b)
print(sala_a._Climatizador__historial)
print(vars(sala_b))
print(hasattr(sala_a, "__consigna"), hasattr(sala_a, "_Climatizador__consigna"))


# =====================================================================
# EXPLICACIÓN TEÓRICA SOLICITADA POR EL ENUNCIADO:
# ¿Por qué hasattr(sala_a, "__consigna") devuelve False si el atributo existe?
# ---------------------------------------------------------------------
# Debido al mecanismo de 'name mangling' (ocultación de nombres) de Python, 
# cualquier atributo que comience con dos guiones bajos (como __consigna) 
# es renombrado automáticamente por el intérprete anteponiendo _NombreDeLaClase 
# (quedando internamente como _Climatizador__consigna). 
# Por tanto, buscar el nombre literal "__consigna" desde fuera mediante hasattr 
# no lo encuentra y devuelve False a menos que se use el nombre modificado 
# (_Climatizador__consigna).
# =====================================================================