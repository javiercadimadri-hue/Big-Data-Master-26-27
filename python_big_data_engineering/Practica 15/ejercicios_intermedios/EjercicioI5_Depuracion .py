# =====================================================================
# EJERCICIO I5 - Depuración del registro de equipos de proyecto
# =====================================================================
# EXPLICACIÓN DE LOS ERRORES EN LA SALIDA INCORRECTA:
# 1. 'miembros' compartía la misma lista en memoria para todos los equipos porque 
#    estaba declarado como un atributo de clase único y no de instancia.
# 2. 'equipos_creados' y 'horas_empresa' salían a 0 a nivel de clase porque el uso 
#    de 'self.' dentro del constructor y métodos creaba variables de instancia 
#    independientes, en lugar de modificar los verdaderos contadores globales.
# 3. 'vars(datos)' contenía 'equipos_creados' y 'horas_empresa' porque al asignarles 
#    valores con 'self.' se colaron dentro del diccionario interno de la instancia 'datos'.
# =====================================================================

class EquipoProyecto:
    # --- ATRIBUTOS DE CLASE (Compartidos y globales) ---
    equipos_creados = 0
    horas_empresa = 0

    def __init__(self, nombre):
        self.nombre = nombre
        self.horas = 0
        self.miembros = []  # Atributo de instancia: cada equipo tiene su propia lista independiente
        
        # Incrementamos el contador global utilizando el nombre de la clase
        EquipoProyecto.equipos_creados += 1

    def incorporar(self, persona, horas):
        # Añadimos la persona a la lista del equipo actual
        self.miembros.append(persona)
        
        # Sumamos las horas particulares del equipo
        self.horas += horas
        
        # Sumamos las horas al contador global de la empresa a nivel de clase
        EquipoProyecto.horas_empresa += horas

    def __str__(self):
        # Representación en texto amigable del estado del equipo
        return f"{self.nombre}: {self.miembros} · {self.horas} h"


# =====================================================================
# CÓDIGO DE PRUEBA (Validación oficial del ejercicio)
# =====================================================================
datos = EquipoProyecto("Data Lake")
ml = EquipoProyecto("Churn ML")

datos.incorporar("Ana", 120)
datos.incorporar("Luis", 80)
ml.incorporar("Sara", 60)

print(datos)
print(ml)
print(EquipoProyecto.equipos_creados, EquipoProyecto.horas_empresa)
print(datos.miembros is ml.miembros)
print(vars(datos))