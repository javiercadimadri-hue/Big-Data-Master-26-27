from .config import FICHERO_SALIDA


class InformeHoteles:
    def __init__(self):
        self._agregados = {}

    def cargar(self, reservas):
        for r in reservas:
            noches_prev, ingresos_prev = self._agregados.get(r.hotel, (0, 0.0))
            self._agregados[r.hotel] = (
                noches_prev + r.noches,
                round(ingresos_prev + r.importe_total, 2),
            )

    def __len__(self):
        return len(self._agregados)

    def por_hotel(self):
        ordenados = sorted(
            self._agregados.items(),
            key=lambda item: item[1][1],
            reverse=True,
        )
        return dict(ordenados)

    def total(self):
        datos = self._agregados.values()
        total_noches = sum(noches for noches, _ in datos)
        total_ingresos = round(sum(ingresos for _, ingresos in datos), 2)
        return total_noches, total_ingresos


def exportar_csv(informe, ruta=FICHERO_SALIDA):
    with open(ruta, "w", encoding="utf-8") as f:
        f.write("hotel,noches,ingresos\n")
        for hotel, (noches, ingresos) in informe.por_hotel().items():
            f.write(f"{hotel},{noches},{ingresos}\n")
    return ruta