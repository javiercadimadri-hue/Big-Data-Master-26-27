class Empleado:

  def __init__(self, id_empleado, nombre, salario_base, departamento):
    self.id_empleado = id_empleado
    self.nombre = nombre
    self.salario_base = salario_base
    self.departamento = departamento

  def mostrar_informacion(self):
    print(f"ID: {self.id_empleado}")
    print(f"Nombre: {self.nombre}")
    print(f"Departamento: {self.departamento}")
    print(f"Salario base: {self.salario_base} €")


class Desarrollador(Empleado):
  lenguaje_principal = ""
  nivel = ""

  def mostrar_informacion(self):
    # Copiamos lo del padre y le añadimos sus atributos específicos
    Empleado.mostrar_informacion(self)
    print(f"Lenguaje principal: {self.lenguaje_principal}")
    print(f"Nivel: {self.nivel}")


class AnalistaDatos(Empleado):
  herramienta_bi = ""
  especialidad = ""

  def mostrar_informacion(self):
    Empleado.mostrar_informacion(self)
    print(f"Herramienta BI: {self.herramienta_bi}")
    print(f"Especialidad: {self.especialidad}")


class AdministradorSistemas(Empleado):
  sistema_operativo = ""
  certificacion = ""

  def mostrar_informacion(self):
    Empleado.mostrar_informacion(self)
    print(f"Sistema operativo: {self.sistema_operativo}")
    print(f"Certificación: {self.certificacion}")


# --- Creación de los 6 objetos (al menos dos por cada subclase) ---

dev1 = Desarrollador("E001", "Ana López", 2800, "Desarrollo")
dev1.lenguaje_principal = "Python"
dev1.nivel = "Senior"

dev2 = Desarrollador("E004", "Mario Ruiz", 2400, "Desarrollo")
dev2.lenguaje_principal = "Java"
dev2.nivel = "Junior"

analista1 = AnalistaDatos("E002", "Carlos Pérez", 2600, "Datos")
analista1.herramienta_bi = "Power BI"
analista1.especialidad = "Análisis de ventas"

analista2 = AnalistaDatos("E005", "Elena Gómez", 2700, "Datos")
analista2.herramienta_bi = "Tableau"
analista2.especialidad = "Big Data"

admin1 = AdministradorSistemas("E003", "Laura Gómez", 2900, "Infraestructura")
admin1.sistema_operativo = "Linux"
admin1.certificacion = "AZ-104"

admin2 = AdministradorSistemas("E006", "David Torres", 2850, "Infraestructura")
admin2.sistema_operativo = "Windows Server"
admin2.certificacion = "CCNA"


# --- Almacenar todos los objetos en una única lista llamada empleados ---
empleados = [dev1, dev2, analista1, analista2, admin1, admin2]


# --- Recorrer la lista e imprimir la información ---
for emp in empleados:
  emp.mostrar_informacion()
  print()  # Línea en blanco para separar cada empleado