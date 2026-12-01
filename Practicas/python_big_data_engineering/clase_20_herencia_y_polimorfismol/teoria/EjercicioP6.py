# --- Parte B: Crear dos clases base ---

class Incidencia:
    def __init__(self, numero, empleado, descripcion):
        self.numero = numero
        self.empleado = empleado
        self.descripcion = descripcion

    def mostrar_informacion(self):
        print(f"Incidencia: {self.numero}")
        print(f"Empleado: {self.empleado}")
        print(f"Descripción: {self.descripcion}")

    def resolver(self):
        print("Solución: revisión general de la incidencia")


class GestionPrioridad:
    def __init__(self, prioridad):
        self.prioridad = prioridad

    def mostrar_prioridad(self):
        if self.prioridad == "alta":
            print("Prioridad: ALTA - atención urgente")
        elif self.prioridad == "media":
            print("Prioridad: MEDIA - atención normal")
        elif self.prioridad == "baja":
            print("Prioridad: BAJA - atención no urgente")


# --- Parte C: Aplicar herencia múltiple ---

class TicketSoporte(Incidencia, GestionPrioridad):
    def __init__(self, numero, empleado, descripcion, prioridad):
        # Llamada explícita a los constructores (como sugiere el enunciado básico)
        Incidencia.__init__(self, numero, empleado, descripcion)
        GestionPrioridad.__init__(self, prioridad)

    def mostrar_detalles(self):
        self.mostrar_informacion()
        self.mostrar_prioridad()


# --- Parte D y E: Crear tres clases especializadas y reutilizar métodos ---

class TicketHardware(TicketSoporte):
    def resolver(self):
        print("Solución: revisar componentes físicos")

    def mostrar_detalles(self):
        super().mostrar_detalles()  # Reutiliza el método de TicketSoporte
        self.resolver()             # Llama al resolver propio de Hardware
        print("Incidencia registrada")


class TicketSoftware(TicketSoporte):
    def resolver(self):
        print("Solución: comprobar y actualizar la aplicación")

    def mostrar_detalles(self):
        super().mostrar_detalles()
        self.resolver()
        print("Incidencia registrada")


class TicketRedes(TicketSoporte):
    def resolver(self):
        print("Solución: verificar la conexión de red")

    def mostrar_detalles(self):
        super().mostrar_detalles()
        self.resolver()
        print("Incidencia registrada")


# --- Parte G: Ampliación con nueva subclase ---

class TicketSeguridad(TicketSoporte):
    def resolver(self):
        print("Solución: comprobar accesos y cambiar credenciales")

    def mostrar_detalles(self):
        super().mostrar_detalles()
        self.resolver()
        print("Incidencia registrada")


# --- Parte F: Aplicar polimorfismo ---

def atender_incidencia(ticket):
    # La función no sabe (ni le importa) si es de hardware, software, etc.
    print("-----------------------------")
    ticket.mostrar_detalles()


# --- Crear objetos (Partes F y G) ---

ticket1 = TicketHardware(101, "Ana", "El ordenador no enciende", "alta")
ticket2 = TicketSoftware(102, "Luis", "La aplicación se bloquea", "media")
ticket3 = TicketRedes(103, "Marta", "No hay conexión a Internet", "alta")
ticket4 = TicketSoftware(104, "Pedro", "No puedo actualizar el programa", "baja")

# Ticket de ampliación
ticket5 = TicketSeguridad(105, "Sara", "Se ha detectado un acceso sospechoso", "alta")

# Guardar en lista y recorrer
tickets = [ticket1, ticket2, ticket3, ticket4, ticket5]

for t in tickets:
    atender_incidencia(t)


# --- Comprobación del MRO ---
print("\n--- ORDEN DE RESOLUCIÓN DE MÉTODOS (MRO) ---")
print(TicketSoporte.__mro__)