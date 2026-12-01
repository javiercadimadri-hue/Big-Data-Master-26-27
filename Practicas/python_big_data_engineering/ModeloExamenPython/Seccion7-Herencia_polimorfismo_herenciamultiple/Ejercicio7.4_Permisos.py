"""
Ejercicio 7.4 · Permisos de usuarios en una aplicación (herencia múltiple con super())

Una aplicación de gestión de contenidos tiene varios tipos de usuario.
Cada tipo suma permisos a los del tipo del que hereda.

Parte A. Crear las clases:
- Usuario       (hereda de -)                      -> añade "leer"
- Editor        (hereda de Usuario)                -> añade "editar"
- Moderador     (hereda de Usuario)                -> añade "borrar comentarios"
- Administrador (hereda de Editor y Moderador)     -> añade "gestionar usuarios"

Requisitos:
1. Todas las clases reciben solo el parámetro nombre. Usuario lo guarda como atributo.
2. El constructor de cada clase llama primero a super().__init__(nombre) y después
   muestra "Configurando <Clase>". Usuario no llama a super() y solo muestra su mensaje.
3. Cada clase tiene un método permisos() que devuelve la lista de permisos.
   Las subclases no repiten los permisos de sus padres: los obtienen con
   super().permisos() y les añaden el suyo.
4. Usuario tiene además un método puede(accion) que devuelve True si la acción
   está en self.permisos().
"""


# ==============================================================================
# 1. CLASE BASE (SUPERCLASE RAÍZ DEL DIAMANTE)
# ==============================================================================
class Usuario:
    def __init__(self, nombre):
        # Guardamos el atributo nombre en la instancia (self)
        self.nombre = nombre
        # Usuario es el tope de nuestra jerarquía (hereda directamente de 'object').
        # Como object.__init__() no acepta el parámetro 'nombre' y es el caso base,
        # aquí NO llamamos a super().__init__(nombre).
        print("Configurando Usuario")

    def permisos(self):
        # Caso base de la cadena cooperativa de permisos: devuelve la lista inicial
        return ["leer"]

    def puede(self, accion):
        # POLIMORFISMO EN ACCIÓN:
        # Aunque este método esté escrito en Usuario, cuando lo llame un objeto
        # Administrador (admin.puede(...)), 'self' será ese Administrador.
        # Por tanto, self.permisos() ejecutará Administrador.permisos() y revisará
        # toda la lista acumulada de permisos, no solo los de Usuario.
        return accion in self.permisos()


# ==============================================================================
# 2. SUBCLASES INTERMEDIAS (HERENCIA SIMPLE DESDE Usuario)
# ==============================================================================
class Editor(Usuario):
    def __init__(self, nombre):
        # OJO: super() NO salta siempre a Usuario. Consulta el MRO de 'self'.
        # Si 'self' es un Administrador, el siguiente en su MRO tras Editor es
        # Moderador, así que esta llamada saltará primero a Moderador.__init__().
        super().__init__(nombre)
        print("Configurando Editor")

    def permisos(self):
        # Obtenemos la lista acumulada desde el siguiente en el MRO y concatenamos
        # el permiso propio creando una lista nueva con '+'
        return super().permisos() + ["editar"]


class Moderador(Usuario):
    def __init__(self, nombre):
        # En un objeto Administrador, después de Moderador en el MRO ya sí viene
        # Usuario, por lo que esta llamada sube finalmente a Usuario.__init__().
        super().__init__(nombre)
        print("Configurando Moderador")

    def permisos(self):
        # Pide los permisos anteriores (los de Usuario) y añade los suyos
        return super().permisos() + ["borrar comentarios"]


# ==============================================================================
# 3. CLASE DERIVADA CON HERENCIA MÚLTIPLE (CIERRE DEL DIAMANTE)
# ==============================================================================
# El orden (Editor, Moderador) marca el MRO:
# Administrador -> Editor -> Moderador -> Usuario -> object
class Administrador(Editor, Moderador):
    def __init__(self, nombre):
        # Inicia la cadena de constructores siguiendo el MRO hacia arriba.
        # Primero bajan todas las llamadas hasta Usuario, y al ir terminando
        # cada constructor (de arriba abajo) se van imprimiendo los mensajes.
        super().__init__(nombre)
        print("Configurando Administrador")

    def permisos(self):
        # Inicia la cadena cooperativa de permisos:
        # Administrador -> Editor -> Moderador -> Usuario
        return super().permisos() + ["gestionar usuarios"]


# ==============================================================================
# 4. PARTE B: BLOQUE DE PRUEBAS
# ==============================================================================
# Al instanciar Administrador("Marina"), se ejecutan los 4 constructores en orden MRO
admin = Administrador("Marina")

# Imprime la lista resultante de sumar los permisos de toda la jerarquía
print(admin.permisos())

# Comprueba si el administrador tiene permiso para cada acción usando Usuario.puede()
print(admin.puede("borrar comentarios"), admin.puede("borrar la base de datos"))

# Muestra la ruta exacta de resolución de métodos (MRO) calculada por Python (algoritmo C3)
print([clase.__name__ for clase in Administrador.__mro__])