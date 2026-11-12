from .config import DESCUENTO_SOCIO, TASA_TURISTICA, TIPO_SOCIO


class Reserva:
    def __init__(self, id_reserva, cliente, hotel, tipo, noches, precio_noche, estado):
        self.id_reserva = id_reserva
        self.cliente = cliente
        self.hotel = hotel
        self.tipo = tipo
        self.noches = noches
        self.precio_noche = precio_noche
        self.estado = estado

    @property
    def es_socio(self):
        return self.tipo == TIPO_SOCIO

    @property
    def importe_total(self):
        base = self.noches * self.precio_noche
        if self.es_socio:
            base *= (1 - DESCUENTO_SOCIO)
        return round(base + (TASA_TURISTICA * self.noches), 2)

    def __repr__(self):
        return (
            f"Reserva(id_reserva={self.id_reserva!r}, cliente={self.cliente!r}, "
            f"hotel={self.hotel!r}, tipo={self.tipo!r}, noches={self.noches}, "
            f"precio_noche={self.precio_noche}, estado={self.estado!r})"
        )