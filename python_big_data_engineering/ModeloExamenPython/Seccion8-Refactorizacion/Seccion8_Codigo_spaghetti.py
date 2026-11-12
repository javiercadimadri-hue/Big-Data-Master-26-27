"""
Sección 8 · Refactorización: de código espagueti a clases (Agencia de viajes)

Objetivo: Reorganizar un programa procedimental lleno de listas con índices numéricos,
condicionales if/elif repetidos y cálculos duplicados, aplicando:
- Encapsulación y abstracción (atributos con nombre y métodos propios).
- Herencia y sobrescritura (reutilizando precio_base() / super().precio_total()).
- Polimorfismo (cada reserva sabe calcular su precio y su unidad sin if/elif).
- Composición (Agencia contiene una lista de objetos Reserva).

Restricciones:
- Sin ningún if/elif que pregunte por el tipo de reserva.
- Sin usar isinstance() para calcular precios.
- Cada regla de precio escrita en un único sitio.
- Ampliable (Parte F: ReservaCrucero) sin tocar ni Reserva ni Agencia.
"""


# ==============================================================================
# 1. SUPERCLASE BASE: Reserva (Parte B)
# ==============================================================================
class Reserva:
    def __init__(self, cliente, destino, cantidad, precio_unitario):
        # Sustituimos las posiciones crípticas r[1], r[4], r[2], r[3]
        # por atributos con nombres claros y autoexplicativos.
        self.cliente = cliente
        self.destino = destino
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario

    def precio_base(self):
        # Cálculo común a absolutamente todas las reservas
        return self.cantidad * self.precio_unitario

    def precio_total(self):
        # En la clase base (y para reservas sin recargos como el tren),
        # el precio total coincide directamente con el precio base.
        return self.precio_base()

    def unidad(self):
        # Valor genérico por defecto; las subclases lo sobrescribirán
        return "unidades"

    def __str__(self):
        # POLIMORFISMO EN __str__:
        # 1. type(self).__name__ obtiene el nombre real de la subclase ("ReservaVuelo", etc.).
        #    Con .replace("Reserva", "").upper() lo transformamos en "VUELO", "HOTEL"...
        # 2. self.unidad() y self.precio_total() ejecutan automáticamente la versión
        #    de la subclase correspondiente sin necesitar ningún if/elif.
        tipo = type(self).__name__.replace("Reserva", "").upper()
        return (
            f"{tipo} | {self.cliente} | {self.destino} | "
            f"{self.cantidad} {self.unidad()} | {round(self.precio_total(), 2)} €"
        )


# ==============================================================================
# 2. SUBCLASES ESPECIALIZADAS (Parte C)
# ==============================================================================
class ReservaVuelo(Reserva):
    # No necesita __init__ porque usa exactamente los mismos 4 atributos que Reserva

    def unidad(self):
        return "pasajeros"

    def precio_total(self):
        # Reutilizamos el precio base con super() + 25 € fijos de tasas
        total = super().precio_total() + 25
        # Este 'if' NO pregunta por el tipo de reserva, sino por una regla de negocio
        # propia del vuelo (suplemento por billete caro)
        if self.precio_unitario > 200:
            total += self.cantidad * 30
        return total


class ReservaHotel(Reserva):
    def unidad(self):
        return "noches"

    def precio_total(self):
        # Partimos del precio base (noches * precio_unitario)
        total = super().precio_total()
        # Aplicamos 10 % de descuento si hay 3 noches o más
        if self.cantidad >= 3:
            total *= 0.9
        # Añadimos 1.5 € por noche de tasa turística
        return total + (self.cantidad * 1.5)


class ReservaTren(Reserva):
    def unidad(self):
        return "billetes"

    # OJO: No hace falta sobrescribir precio_total() en ReservaTren.
    # Como el tren no tiene tasas ni descuentos, hereda directamente
    # Reserva.precio_total(), que devuelve self.precio_base().


# ==============================================================================
# 3. COMPOSICIÓN: Clase Agencia (Parte D)
# ==============================================================================
class Agencia:
    def __init__(self):
        # La agencia nace vacía y acumulará objetos de cualquier subclase de Reserva
        self.reservas = []

    def agregar(self, reserva):
        self.reservas.append(reserva)

    def mostrar(self):
        # Al hacer print(r), Python invoca automáticamente Reserva.__str__()
        for r in self.reservas:
            print(r)

    def total(self):
        # Polimorfismo puro: cada objeto r sabe calcular su propio precio_total()
        return sum([r.precio_total() for r in self.reservas])

    def contar_superiores_a(self, importe):
        # Reutilizamos r.precio_total() sin duplicar ni una sola fórmula de cálculo
        return len([r for r in self.reservas if r.precio_total() > importe])


# ==============================================================================
# 4. AMPLIACIÓN SIN TOCAR EL CÓDIGO EXISTENTE (Parte F)
# ==============================================================================
class ReservaCrucero(Reserva):
    # Añadimos un nuevo producto comercializando cruceros sin modificar
    # ni una sola línea de Reserva ni de Agencia (Principio Abierto/Cerrado).
    def unidad(self):
        return "camarotes"

    def precio_total(self):
        # Precio base (camarotes * precio) más un 12 % de tasas portuarias
        return super().precio_total() * 1.12


# ==============================================================================
# 5. PROGRAMA PRINCIPAL (Partes E y F)
# ==============================================================================
agencia = Agencia()
agencia.agregar(ReservaVuelo("Ana López", "Madrid-Roma", 2, 120.0))
agencia.agregar(ReservaHotel("Luis Pérez", "Hotel Mar Azul", 3, 85.0))
agencia.agregar(ReservaTren("Marta Gil", "Madrid-Sevilla", 1, 45.0))
agencia.agregar(ReservaVuelo("Pablo Ruiz", "Madrid-Nueva York", 1, 300.0))
agencia.agregar(ReservaHotel("Eva Sanz", "Hotel Centro", 2, 140.0))

print("--- SALIDA PARTE E (Catálogo inicial) ---")
agencia.mostrar()
print(f"TOTAL AGENCIA: {round(agencia.total(), 2)} €")
print(f"Reservas de más de 200 €: {agencia.contar_superiores_a(200)}")

# Añadimos el crucero de la Parte F y comprobamos el nuevo estado
agencia.agregar(ReservaCrucero("Jorge Vidal", "Crucero Mediterráneo", 1, 900.0))

print("\n--- SALIDA PARTE F (Tras añadir el crucero) ---")
agencia.mostrar()
print(f"TOTAL AGENCIA: {round(agencia.total(), 2)} €")
print(f"Reservas de más de 200 €: {agencia.contar_superiores_a(200)}")