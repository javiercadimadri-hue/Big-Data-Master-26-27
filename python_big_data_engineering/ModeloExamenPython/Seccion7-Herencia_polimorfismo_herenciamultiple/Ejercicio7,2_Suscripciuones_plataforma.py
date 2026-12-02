"""
Ejercicio 7.2 · Suscripciones de una plataforma de series

Una plataforma de series ofrece varios tipos de suscripción.

1. Crea una superclase Suscripcion con usuario y cuota_base, y los métodos:
   - precio_mensual(), que devuelve la cuota base;
   - ficha(), que devuelve "<usuario> (<tipo>): <precio> €". <tipo> es el nombre de la clase y <precio> se muestra con 2 decimales. Pista: type(self).__name__.

2. Crea estas subclases:
   - Familiar: recibe además perfiles_extra y cuesta la cuota base más 3 € por cada perfil extra;
   - Anual: tiene un 15 % de descuento sobre la cuota base;
   - ConAnuncios: cuesta el 60 % de la cuota base.

3. Recorre la lista de suscripciones mostrando la ficha de cada una y calcula los ingresos mensuales totales con sum() y una comprehension.
"""


class Suscripcion:
    def __init__(self, usuario, cuota_base):
        self.usuario = usuario
        self.cuota_base = cuota_base

    def precio_mensual(self):
        return self.cuota_base

    def ficha(self):
        return f"{self.usuario} ({type(self).__name__}): {self.precio_mensual():.2f} €"


class Familiar(Suscripcion):
    def __init__(self, usuario, cuota_base, perfiles_extra):
        super().__init__(usuario, cuota_base)
        self.perfiles_extra = perfiles_extra

    def precio_mensual(self):
        return super().precio_mensual() + (3 * self.perfiles_extra)


class Anual(Suscripcion):
    def precio_mensual(self):
        return super().precio_mensual() * 0.85


class ConAnuncios(Suscripcion):
    def precio_mensual(self):
        return super().precio_mensual() * 0.60


suscripciones = [
    Suscripcion("Carlos", 12),
    Familiar("Lucía", 12, 2),
    Anual("Sergio", 12),
    ConAnuncios("Nerea", 12),
]

for s in suscripciones:
    print(s.ficha())

ingresos_totales = sum([s.precio_mensual() for s in suscripciones])
print(f"Ingresos mensuales: {ingresos_totales:.2f} €")