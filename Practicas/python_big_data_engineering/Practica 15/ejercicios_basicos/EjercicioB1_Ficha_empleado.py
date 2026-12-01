# =====================================================================
# EJERCICIO B1 - Ficha de empleado del equipo de datos
# =====================================================================
class Empleado:
    # Constructor: Inicializa los datos personales, salariales y la lista vacía de proyectos
    def __init__(self, nombre, departamento, salario_bruto):
        self.nombre = nombre
        self.departamento = departamento
        self.salario_bruto = salario_bruto
        self.proyectos = []  # Atributo de instancia: lista vacía para almacenar los proyectos

    def asignar_proyecto(self, proyecto):
        # Añade el proyecto a la lista únicamente si no estaba ya asignado previamente
        if proyecto not in self.proyectos:
            self.proyectos.append(proyecto)

    def salario_neto_mensual(self, retencion=0.15):
        # 1. Calcula el salario neto anual aplicando el porcentaje de retención (por defecto 0.15)
        salario_neto_anual = self.salario_bruto * (1 - retencion)
        
        # 2. Divide el neto anual entre 14 pagas y redondea el resultado a 2 decimales
        neto_mensual = salario_neto_anual / 14
        return round(neto_mensual, 2)

    def __str__(self):
        # Representación en texto con el formato exacto requerido por el enunciado
        num_proyectos = len(self.proyectos)
        return f"{self.nombre} ({self.departamento}) · {num_proyectos} proyectos"


# =====================================================================
# CÓDIGO DE PRUEBA (Validación oficial del ejercicio)
# =====================================================================
lucia = Empleado("Lucía Ortega", "Data Platform", 42000)
mario = Empleado("Mario Gil", "BI", 35000)

lucia.asignar_proyecto("Migración a Lakehouse")
lucia.asignar_proyecto("Catálogo de datos")
lucia.asignar_proyecto("Migración a Lakehouse")  # Este está duplicado, no se añadirá otra vez

print(lucia)
print(mario)
print(lucia.proyectos)
print(lucia.salario_neto_mensual())
print(lucia.salario_neto_mensual(0.20))
print(mario.salario_neto_mensual())