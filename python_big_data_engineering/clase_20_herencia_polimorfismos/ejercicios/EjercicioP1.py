class Empleado:
    def __init__(self,empleado_id,nombre,salario_base,departamento):
        self.empleado_id=empleado_id
        self.nombre=nombre
        self.salario_base=salario_base
        self.departamento=departamento
       

    def mostrar_informacion(self):
        print("Empleado_id: ",self.empleado_id)
        print("Nombre: ",self.nombre)
        print("Salario_base: ",self.salario_base)
        print("Departamento: ",self.departamento)
        print("----------------------------------------")
class Desarrollador(Empleado):
    lenguaje_principal=""
    nivel=""
    def mostrar_informacion(self):
        print("Empleado_id: ",self.empleado_id)
        print("Nombre: ",self.nombre)
        print("Salario_base: ",self.salario_base)
        print("Departamento: ",self.departamento)
        print("Lenguaje_principal: ",self.lenguaje_principal)
        print("nivel: ",self.nivel)
        print("----------------------------------------")
class AnalistaDatos(Empleado):
    herramienta_bi=""
    especialidad=""
    def mostrar_informacion(self):
        print("Empleado_id: ",self.empleado_id)
        print("Nombre: ",self.nombre)
        print("Salario_base: ",self.salario_base)
        print("Departamento: ",self.departamento)
        print("herramienta_bi: ",self.herramienta_bi)
        print("especialidad: ",self.especialidad)
        print("----------------------------------------")

class AdministradorSistemas(Empleado):
    sistema_operativo=""
    certificacion=""
    def mostrar_informacion(self):
            print("Empleado_id: ",self.empleado_id)
            print("Nombre: ",self.nombre)
            print("Salario_base: ",self.salario_base)
            print("Departamento: ",self.departamento)
            print("sistema_operativo: ",self.sistema_operativo)
            print("certificacion: ",self.certificacion)
            print("----------------------------------------")
d1=Desarrollador(1,"Javier",1400,"Instagram")
d1.lenguaje_principal="python"
d1.nivel="alto"
a1=AnalistaDatos(2,"Daniel",2400,"IA")
a1.herramienta_bi="Power BI"
a1.especialidad="Deportes"
a2=AdministradorSistemas(3,"Ruben",2100,"Sistemas") 
a2.sistema_operativo="Linux"
a2.certificacion="DP-800"
d1.mostrar_informacion()
a1.mostrar_informacion()
a2.mostrar_informacion()
    