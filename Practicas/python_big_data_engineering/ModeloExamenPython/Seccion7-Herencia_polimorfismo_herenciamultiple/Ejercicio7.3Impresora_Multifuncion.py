"""
Ejercicio 7.3 · Impresora multifunción (herencia múltiple)

1. Crea una clase EquipoOficina con un atributo modelo y un método encender()
   que muestre "<modelo>: encendido".
2. Crea dos clases que hereden de EquipoOficina:
   - Impresora, con un método imprimir(documento) que muestre "Imprimiendo <documento>";
   - Escaner, con un método escanear(documento) que muestre "Escaneando <documento>".
3. Crea una clase Multifuncion que herede de Impresora y de Escaner, con un método
   fotocopiar(documento) que reutilice los dos anteriores.
4. Además, cada clase debe sobrescribir un método descripcion() que use super(),
   para que en un objeto Multifuncion se obtenga la descripción completa.
"""


# ==============================================================================
# 1. CLASE BASE (SUPERCLASE RAÍZ)
# ==============================================================================
class EquipoOficina:
    def __init__(self, modelo):
        # Guardamos el nombre/modelo del dispositivo como atributo de instancia
        self.modelo = modelo

    def encender(self):
        # Método común que heredarán todas las subclases sin necesidad de reescribirlo
        print(f"{self.modelo}: encendido")

    def descripcion(self):
        # CASO BASE de la cadena de llamadas con super().
        # Como EquipoOficina hereda directamente de 'object' (y object no tiene
        # método descripcion()), aquí NO llamamos a super().descripcion().
        # Cortamos la cadena devolviendo el texto inicial.
        return "Equipo de oficina"


# ==============================================================================
# 2. SUBCLASES INTERMEDIAS (HERENCIA SIMPLE DESDE EquipoOficina)
# ==============================================================================
class Impresora(EquipoOficina):
    # No definimos __init__ porque hereda automáticamente el de EquipoOficina

    def imprimir(self, documento):
        print(f"Imprimiendo {documento}")

    def descripcion(self):
        # OJO AQUÍ: super() NO apunta siempre al padre directo (EquipoOficina).
        # Python consulta el MRO de la instancia real (self).
        # Si self es un objeto Multifuncion, el siguiente en su MRO tras Impresora
        # es Escaner, así que super().descripcion() saltará a Escaner.descripcion().
        return f"{super().descripcion()} + Impresora"


class Escaner(EquipoOficina):
    # También hereda __init__ y encender() de EquipoOficina

    def escanear(self, documento):
        print(f"Escaneando {documento}")

    def descripcion(self):
        # En un objeto Multifuncion, el siguiente en el MRO después de Escaner
        # ya sí es EquipoOficina, por lo que esta llamada sube a la clase raíz.
        return f"{super().descripcion()} + Escáner"


# ==============================================================================
# 3. CLASE DERIVADA CON HERENCIA MÚLTIPLE (HERENCIA EN DIAMANTE)
# ==============================================================================
# El orden entre paréntesis (Impresora, Escaner) es clave porque define el MRO
# (Method Resolution Order): primero buscará en Impresora y luego en Escaner.
class Multifuncion(Impresora, Escaner):
    def fotocopiar(self, documento):
        # Reutilizamos los métodos heredados de ambas ramas usando self.
        # Según la salida esperada, primero escanea y después imprime:
        self.escanear(documento)
        self.imprimir(documento)

    def descripcion(self):
        # Inicia la cadena de llamadas cooperativas hacia arriba según el MRO:
        # Multifuncion -> Impresora -> Escaner -> EquipoOficina
        return f"{super().descripcion()} + Multifunción"


# ==============================================================================
# 4. BLOQUE DE PRUEBAS
# ==============================================================================
# Al instanciar Multifuncion("OfiPro 300"), Python busca __init__ siguiendo el MRO:
# Multifuncion (no tiene) -> Impresora (no tiene) -> Escaner (no tiene) -> EquipoOficina (¡lo encuentra!)
equipo = Multifuncion("OfiPro 300")

# Ejecuta EquipoOficina.encender()
equipo.encender()

# Ejecuta Multifuncion.fotocopiar(), que a su vez llama a escanear() e imprimir()
equipo.fotocopiar("contrato.pdf")

# Construye la descripción completa encadenando todos los super().descripcion()
print(equipo.descripcion())

# __mro__ es una tupla con las clases en el orden exacto en que Python las revisa.
# Con esta comprensión de lista extraemos solo el nombre legible (__name__) de cada clase.
print([clase.__name__ for clase in Multifuncion.__mro__])