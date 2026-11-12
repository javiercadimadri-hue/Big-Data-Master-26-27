# =====================================================================
# CLASE FRANJA HORARIA: Gestiona intervalos de tiempo en formato "HH:MM"
# =====================================================================
class FranjaHoraria:
    def __init__(self, inicio, fin):
        # Convertimos los textos "HH:MM" a minutos totales desde las 00:00 
        # y los guardamos en atributos privados tal como pide el enunciado.
        self.__inicio_min = self._a_minutos(inicio)
        self.__fin_min = self._a_minutos(fin)

    def _a_minutos(self, texto):
        # Método auxiliar interno: recibe "HH:MM", lo separa, 
        # y calcula los minutos totales (horas * 60 + minutos).
        partes = texto.split(":")
        horas = int(partes[0])
        minutos = int(partes[1])
        return horas * 60 + minutos

    def _a_texto(self, minutos):
        # Método auxiliar inverso: transforma minutos totales de vuelta a formato "HH:MM" con ceros a la izquierda.
        horas = minutos // 60
        mins = minutos % 60
        return f"{horas:02d}:{mins:02d}"

    def __len__(self):
        # Método mágico len(): devuelve la duración de la franja en minutos.
        return self.__fin_min - self.__inicio_min

    def __contains__(self, hora_texto):
        # Método mágico 'in': comprueba si una hora en texto ("HH:MM") está dentro de la franja.
        # Nota: incluye el inicio y excluye estrictamente el fin (inicio <= hora < fin).
        hora_min = self._a_minutos(hora_texto)
        return self.__inicio_min <= hora_min < self.__fin_min

    def solapa(self, otra):
        # Comprueba si esta franja se solapa con otra compartiendo al menos un minuto.
        # La condición matemática de solape entre dos intervalos [A, B] y [C, D] es: max(A, C) < min(B, D)
        return max(self.__inicio_min, otra.__inicio_min) < min(self.__fin_min, otra.__fin_min)

    def __lt__(self, otra):
        # Método mágico '<': compara dos franjas por su hora de inicio (permite ordenarlas automáticamente).
        return self.__inicio_min < otra.__inicio_min

    def __str__(self):
        # Representación en texto de la franja con el formato exacto "HH:MM-HH:MM".
        return f"{self._a_texto(self.__inicio_min)}-{self._a_texto(self.__fin_min)}"


# =====================================================================
# CLASE SALA: Gestiona la sala, su aforo y la lista de reservas
# =====================================================================
class Sala:
    def __init__(self, nombre, capacidad):
        self.nombre = nombre
        self.capacidad = capacidad
        self.__reservas = []  # Lista privada; cada elemento es una tupla: (franja, responsable, asistentes)

    def reservar(self, inicio, fin, responsable, asistentes):
        # 1. Creamos el objeto FranjaHoraria para la nueva reserva solicitada
        nueva_franja = FranjaHoraria(inicio, fin)

        # 2. Comprobación de aforo: Si los asistentes superan la capacidad de la sala
        if asistentes > self.capacidad:
            return "RECHAZADA: aforo"

        # 3. Comprobación de solapamiento: Recorremos las reservas existentes buscando choques
        for franja_existente, resp_existente, asis_existente in self.__reservas:
            if nueva_franja.solapa(franja_existente):
                return f"RECHAZADA: solapa con {franja_existente} ({resp_existente})"

        # 4. Si pasa todas las validaciones, añadimos la tupla a nuestra lista privada de reservas
        self.__reservas.append((nueva_franja, responsable, asistentes))
        
        # Ordenamos la lista automáticamente por hora de inicio gracias al operador '<' que hicimos en FranjaHoraria
        self.__reservas.sort(key=lambda r: r[0])

        return f"OK {nueva_franja}"

    def ocupada_a(self, hora_texto):
        # Comprueba si a una hora concreta ("HH:MM") la sala está ocupada.
        # Si lo está, devuelve el nombre del responsable; si no hay reserva a esa hora, devuelve None.
        for franja, responsable, asistentes in self.__reservas:
            if hora_texto in franja:
                return responsable
        return None

    def ocupacion(self, jornada_min=600):
        # Calcula el porcentaje de una jornada laboral (por defecto 600 min = 10 horas) que está reservado.
        # Sumamos la duración (len) de todas las franjas de la sala.
        minutos_totales_reservados = sum(len(franja) for franja, _, _ in self.__reservas)
        porcentaje = (minutos_totales_reservados * 100) / jornada_min
        return round(porcentaje, 1) # Redondeado a 1 decimal

    def agenda(self):
        # Genera un texto con todas las reservas ordenadas, una por línea, con formato: "09:00-10:00 · Ana (6 pers.)"
        lineas = []
        for franja, responsable, asistentes in self.__reservas:
            lineas.append(f"{franja} · {responsable} ({asistentes} pers.)")
        return "\n".join(lineas)


# =====================================================================
# CÓDIGO DE PRUEBA (Validación oficial del ejercicio)
# =====================================================================
sala = Sala("Atlas", 8)
print(sala.reservar("10:00", "11:30", "Ana", 6))
print(sala.reservar("09:00", "10:00", "Luis", 4))
print(sala.reservar("11:00", "12:00", "Marta", 5))
print(sala.reservar("12:00", "12:45", "Iker", 12))
print(sala.reservar("15:15", "16:00", "Iker", 7))
print(sala.agenda())
print(sala.ocupada_a("10:59"), sala.ocupada_a("11:30"), sala.ocupada_a("15:15"))
print("Ocupación:", sala.ocupacion(), "%")
f = FranjaHoraria("08:45", "09:20")
print(f, len(f), "09:20" in f)