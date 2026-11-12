from .config import ESTADO_ANULADA
from .modelos import Reserva


def parsear(linea):
    return [campo.strip() for campo in linea.split(",")]


def es_valida(campos):
    if len(campos) != 7:
        return False
    try:
        noches = int(campos[4])
        precio = float(campos[5])
        return noches > 0 and precio >= 0
    except ValueError:
        return False


def a_reserva(campos):
    return Reserva(
        id_reserva=campos[0],
        cliente=campos[1].title(),
        hotel=campos[2].title(),
        tipo=campos[3].lower(),
        noches=int(campos[4]),
        precio_noche=float(campos[5]),
        estado=campos[6].lower(),
    )


def transformar(lineas):
    filas_parseadas = list(map(parsear, lineas))
    errores = [campos[0] for campos in filas_parseadas if not es_valida(campos)]

    filas_validas = list(filter(es_valida, filas_parseadas))
    reservas_validas = list(map(a_reserva, filas_validas))

    anuladas = [r.id_reserva for r in reservas_validas if r.estado == ESTADO_ANULADA]
    activas = list(filter(lambda r: r.estado != ESTADO_ANULADA, reservas_validas))

    return activas, errores, anuladas