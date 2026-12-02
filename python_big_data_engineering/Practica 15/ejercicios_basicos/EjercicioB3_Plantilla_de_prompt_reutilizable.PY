# =====================================================================
# EJERCICIO B3 - Plantilla de prompt reutilizable - IA Generativa
# =====================================================================
class PlantillaPrompt:
    def __init__(self, rol, tarea, formato_salida="texto libre"):
        self.rol = rol                              # Rol que adoptará la IA
        self.tarea = tarea                          # Tarea específica que debe realizar
        self.formato_salida = formato_salida      # Formato de salida esperado (por defecto "texto libre")
        self.restricciones = []                     # Lista vacía para almacenar las restricciones añadidas

    def agregar_restriccion(self, texto):
        # Añade una nueva regla o restricción a la lista
        self.restricciones.append(texto)

    def construir(self, entrada):
        # Construye el prompt final uniendo líneas con "\n" tal como indica la pista
        lineas = []
        
        # 1. Añadimos el rol
        lineas.append(f"Actúa como {self.rol}.")
        
        # 2. Añadimos la tarea
        lineas.append(f"Tarea: {self.tarea}")
        
        # 3. Si hay restricciones configuradas, las añadimos con viñetas de guion
        if self.restricciones:
            lineas.append("Restricciones:")
            for r in self.restricciones:
                lineas.append(f"- {r}")
                
        # 4. Añadimos el formato de salida
        lineas.append(f"Formato de salida: {self.formato_salida}")
        
        # 5. Añadimos la entrada del usuario entrecomillada con tres comillas dobles
        lineas.append(f'Entrada: """{entrada}"""')
        
        # Unimos todas las líneas con saltos de línea para formar el texto final del prompt
        return "\n".join(lineas)

    def __repr__(self):
        # Representación técnica del objeto mostrando el rol y el número total de restricciones añadidas
        num_restricciones = len(self.restricciones)
        return f"PlantillaPrompt(rol='{self.rol}', restricciones={num_restricciones})"


# =====================================================================
# CÓDIGO DE PRUEBA (Validación oficial del ejercicio)
# =====================================================================
clasificador = PlantillaPrompt(
    "analista de experiencia de cliente",
    "clasifica el sentimiento de la reseña como POSITIVO, NEUTRO O NEGATIVO",
    "JSON con las claves sentimiento y motivo"
)
clasificador.agregar_restriccion("No inventes información que no aparezca en la reseña")
clasificador.agregar_restriccion("El motivo debe tener como máximo 15 palabras")

print(repr(clasificador))
print(clasificador.construir("El portátil llegó en 24 h pero la batería dura la mitad de lo anunciado."))
print("---")

resumen = PlantillaPrompt("redactor técnico", "resume la incidencia en una frase")
print(resumen.construir("El TPV de la tienda 14 no imprime tickets desde las 10:00."))