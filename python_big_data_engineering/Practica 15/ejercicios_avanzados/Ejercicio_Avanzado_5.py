class Tarea:
    """
    Representa una tarea dentro de la obra con su código, descripción, duración y dependencias.
    """
    def __init__(self, codigo, descripcion, duracion, dependencias=None):
        self.codigo = codigo
        self.descripcion = descripcion
        self.duracion = duracion
        # Usamos None por defecto para evitar mutabilidad compartida y creamos la lista dentro
        self.dependencias = list(dependencias) if dependencias is not None else []
        
        # Atributos de tiempo que empiezan en None
        self.inicio = None
        self.fin = None

    def __repr__(self):
        return f"Tarea({self.codigo}, {self.duracion}d)"


class Proyecto:
    """
    Gestiona un conjunto de tareas y su planificación temporal basada en dependencias.
    """
    def __init__(self, nombre):
        self.nombre = nombre
        self.__tareas = {}  # Diccionario privado {codigo: Tarea}

    def __add__(self, otra):
        """Añade una Tarea al proyecto si es una instancia válida."""
        if isinstance(otra, Tarea):
            self.__tareas[otra.codigo] = otra
        return self

    def __len__(self):
        """Número de tareas en el proyecto."""
        return len(self.__tareas)

    def dependencias_rotas(self):
        """
        Devuelve una lista ordenada de textos 'T7 -> T9' para cada dependencia 
        que apunta a una tarea que no existe en el proyecto.
        """
        rotas = []
        for tarea in self.__tareas.values():
            for dep in tarea.dependencias:
                if dep not in self.__tareas:
                    rotas.append(f"{tarea.codigo} -> {dep}")
        return sorted(rotas)

    def orden_ejecucion(self):
        """
        Devuelve la lista de códigos en un orden válido (ordenación topológica).
        """
        pendientes = set(self.__tareas.keys())
        colocadas = []

        while pendientes:
            # Buscamos tareas cuyas dependencias ya estén todas en colocadas
            listas_para_ejecutar = []
            for cod in pendientes:
                tarea = self.__tareas[cod]
                if all(d in colocadas for d in tarea.dependencias):
                    listas_para_ejecutar.append(cod)

            # Si no hay ninguna lista, significa que hay un ciclo de dependencias
            if not listas_para_ejecutar:
                return None

            # Ordenamos alfabéticamente para elegir la menor
            listas_para_ejecutar.sort()
            siguiente = listas_para_ejecutar[0]

            colocadas.append(siguiente)
            pendientes.remove(siguiente)

        return colocadas

    def planificar(self):
        """
        Recorre el orden y asigna a cada tarea:
        - inicio = mayor fin de sus dependencias (0 si no tiene)
        - fin = inicio + duracion
        Devuelve True si pudo planificar o False si hay ciclo o dependencias rotas.
        """
        # 1. Comprobamos si hay dependencias rotas (Corregido sin usar :=)
        if self.dependencias_rotas():
            return False

        # 2. Obtenemos el orden válido
        orden = self.orden_ejecucion()
        if orden is None:
            return False

        # 3. Planificamos los tiempos
        for cod in orden:
            tarea = self.__tareas[cod]
            if not tarea.dependencias:
                tarea.inicio = 0
            else:
                # Inicio = el mayor de los fines de sus dependencias
                max_fin_dep = max(self.__tareas[d].fin for d in tarea.dependencias)
                tarea.inicio = max_fin_dep
            
            tarea.fin = tarea.inicio + tarea.duracion

        return True

    def duracion_total(self):
        """Devuelve el mayor fin de todas las tareas (duración total del proyecto)."""
        if not self.__tareas:
            return 0
        return max(t.fin for t in self.__tareas.values() if t.fin is not None)

    def ruta_critica(self):
        """
        Empezando por la tarea que termina la última, va hacia atrás eligiendo 
        en cada paso la dependencia cuyo fin coincide con el inicio de la tarea actual.
        """
        self.planificar()
        tareas_planificadas = [t for t in self.__tareas.values() if t.fin is not None]
        if not tareas_planificadas:
            return []

        # Buscamos la última tarea en terminar (la de mayor fin)
        ultima = max(tareas_planificadas, key=lambda t: t.fin)
        camino_inverso = [ultima.codigo]
        actual = ultima

        while actual.dependencias:
            # Filtrar dependencias cuyo fin coincide con el inicio de la actual
            candidatas = []
            for d in actual.dependencias:
                dep_tarea = self.__tareas[d]
                if dep_tarea.fin == actual.inicio:
                    candidatas.append(dep_tarea)

            if not candidatas:
                break

            # Ordenar por código alfabético ascendente y coger la primera
            candidatas.sort(key=lambda t: t.codigo)
            siguiente = candidatas[0]
            camino_inverso.append(siguiente.codigo)
            actual = siguiente

        # Invertimos para que vaya del principio al final
        return list(reversed(camino_inverso))

    def diagrama(self):
        """Genera una línea por tarea, en orden de ejecución, con un diagrama de Gantt en texto."""
        self.planificar()
        orden = self.orden_ejecucion()
        if not orden:
            return "Proyecto no planificable"

        duracion_max = self.duracion_total()
        lineas = []

        for cod in orden:
            t = self.__tareas[cod]
            # Construimos la barra de Gantt
            barra_espacios = " " * t.inicio
            barra_bloques = "█" * t.duracion
            relleno_final = " " * (duracion_max - t.fin)
            
            barra_gantt = barra_espacios + barra_bloques + relleno_final
            
            # Formato esperado por el ejercicio
            linea = f"{t.codigo:<3} {t.descripcion:<20} | {barra_gantt} | {t.inicio}-{t.fin}"
            lineas.append(linea)

        return "\n".join(lineas)


# =====================================================================
# CÓDIGO DE PRUEBA PROVISTO POR EL EJERCICIO
# =====================================================================

obra = Proyecto("Nave logística Getafe")
obra + Tarea("T1", "Licencias", 4, ["T8"])
obra + Tarea("T2", "Cimentación", 6, ["T1"])
obra + Tarea("T3", "Estructura", 8, ["T12"])  # T12 no existe (dependencia rota)
obra + Tarea("T4", "Acometida eléctrica", 3, ["T1"])
obra + Tarea("T5", "Cubierta", 5, ["T3"])
obra + Tarea("T6", "Instalaciones", 7, ["T3", "T4"])
obra + Tarea("T7", "Acabados", 4, ["T5", "T6"])
obra + Tarea("T8", "Proyecto técnico", 3)

print(len(obra), obra.planificar(), obra.dependencias_rotas())
print(obra.orden_ejecucion())

# Corregimos la dependencia rota de T3 apuntando a T1 para que pueda planificar bien
obra._Proyecto__tareas["T3"] = Tarea("T3", "Estructura", 8, ["T1"])

print(obra.planificar())
print(obra.diagrama())
print(f"Duración total: {obra.duracion_total()} días")
print("Ruta crítica:", " -> ".join(obra.ruta_critica()))

ciclo = Proyecto("Con ciclo")
ciclo + Tarea("A", "Diseño", 2, ["C"])
ciclo + Tarea("B", "Revisión", 1, ["A"])
ciclo + Tarea("C", "Aprobación", 1, ["B"])
print(ciclo.orden_ejecucion(), ciclo.planificar())

roto = Proyecto("Incompleto")
roto + Tarea("X1", "Pedido", 2, ["X0", "X9"])
print(roto.dependencias_rotas(), roto.planificar())
print(Tarea("Z1", "Prueba", 1).dependencias is Tarea("Z2", "Prueba", 1).dependencias)