from .carga import InformeHoteles
from .extraccion import leer_lineas
from .transformacion import transformar


def ejecutar_pipeline(texto):
    lineas = leer_lineas(texto)
    activas, errores, anuladas = transformar(lineas)

    informe = InformeHoteles()
    informe.cargar(activas)

    return {
        "leidas": len(lineas),
        "errores": errores,
        "anuladas": anuladas,
        "informe": informe,
    }