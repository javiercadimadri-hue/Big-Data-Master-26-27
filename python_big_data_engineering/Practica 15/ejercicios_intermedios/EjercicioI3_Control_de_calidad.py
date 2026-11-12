# ==========================================
# CLASE REGLA DE CALIDAD
# ==========================================
class ReglaCalidad:
    # Constructor: Define los parámetros de una regla individual
    def __init__(self, columna, tipo, obligatoria=True, minimo=None):
        self.columna = columna          # Nombre de la columna a comprobar (ej: "importe")
        self.tipo = tipo                # Tipo de dato esperado ("int", "float", "str")
        self.obligatoria = obligatoria  # True por defecto (si no se especifica)
        self.minimo = minimo            # Límite mínimo opcional (None por defecto)

    def comprobar(self, registro):
        # 1. Obtenemos el valor de la columna en el diccionario del registro
        valor = registro.get(self.columna)

        # 2. Primera comprobación: Si el valor no está o es None
        if valor is None:
            if self.obligatoria:
                return f"{self.columna}: falta"  # Error si era obligatoria
            else:
                return None  # Si no es obligatoria, se da por buena

        # 3. Segunda comprobación: Si el tipo de dato no coincide con el esperado
        # type(valor).__name__ nos da el nombre del tipo en texto (ej: "int", "str")
        if type(valor).__name__ != self.tipo:
            return f"{self.columna}: se esperaba {self.tipo}"

        # 4. Tercera comprobación: Si hay un valor mínimo y el número es menor
        if self.minimo is not None and valor < self.minimo:
            return f"{self.columna}: menor que {self.minimo}"

        # 5. Si pasa todas las validaciones sin errores, devuelve None (todo correcto)
        return None

    def __repr__(self):
        # Representación técnica del objeto para depuración (debugging)
        if self.minimo is not None:
            return f"Regla({self.columna}:{self.tipo}>={self.minimo})"
        elif not self.obligatoria:
            return f"Regla({self.columna}:{self.tipo}?)"
        else:
            return f"Regla({self.columna}:{self.tipo})"


# ==========================================
# CLASE VALIDADOR DE LOTE (Data Quality)
# ==========================================
class ValidadorLote:
    def __init__(self, nombre):
        self.nombre = nombre       # Nombre identificativo del validador
        self.__reglas = []         # Lista privada para guardar las reglas de calidad
        self.validos = []          # Lista pública donde se almacenarán los registros limpios
        self.rechazados = []       # Lista pública donde se almacenarán los registros con errores

    def __iadd__(self, regla):
        # Permite añadir reglas usando el operador "+=" (ej: validador += regla1)
        self.__reglas.append(regla)
        return self

    def __len__(self):
        # Permite usar la función len(validador) para saber cuántas reglas hay configuradas
        return len(self.__reglas)

    def validar(self, registro):
        # Recorre todas las reglas y comprueba un único registro. 
        # Devuelve una lista con todos los errores que encuentre.
        errores = []
        for regla in self.__reglas:
            error = regla.comprobar(registro)
            if error is not None:  # Si hay error (no es None), lo guardamos
                errores.append(error)
        return errores

    def procesar(self, lote):
        # 1. Vacía las listas de válidos y rechazados para empezar limpios en cada procesamiento
        self.validos.clear()
        self.rechazados.clear()

        # 2. Recorre cada registro (diccionario) del lote de datos recibido
        for registro in lote:
            # Validamos el registro contra todas nuestras reglas
            errores = self.validar(registro)

            # 3. Si la lista de errores está vacía, el registro es correcto -> va a 'validos'
            if not errores:
                self.validos.append(registro)
            else:
                # Si tiene errores, va a 'rechazados' guardado como una tupla: (registro, lista_de_errores)
                self.rechazados.append((registro, errores))

    def tasa_calidad(self):
        # Calcula el porcentaje de registros válidos respecto al total procesado (redondeado a 1 decimal)
        total_registros = len(self.validos) + len(self.rechazados)
        
        # Evitamos división entre cero por si el lote estaba vacío
        if total_registros == 0:
            return 0.0
        
        porcentaje = (len(self.validos) * 100) / total_registros
        return round(porcentaje, 1)

    def __str__(self):
        # Genera el informe detallado con el formato exacto requerido por el enunciado
        tasa = self.tasa_calidad()
        lineas = [
            f"Validador {self.nombre} · {len(self.__reglas)} reglas",
            f"Válidos: {len(self.validos)} | Rechazados: {len(self.rechazados)} | Calidad: {tasa} %"
        ]
        
        # Recorremos los rechazados para formatear cada línea con su ID y sus errores unidos por punto y coma
        for registro, errores in self.rechazados:
            id_pedido = registro.get("id_pedido", "N/A")
            texto_errores = "; ".join(errores)
            lineas.append(f"  - {id_pedido}: {texto_errores}")
            
        return "\n".join(lineas)


# ==========================================
# CÓDIGO DE PRUEBA (Fuera de las clases)
# ==========================================
validador = ValidadorLote("pedidos_silver")
validador += ReglaCalidad("id_pedido", "int")
validador += ReglaCalidad("cliente", "str")
validador += ReglaCalidad("importe", "float", minimo=0.01)
validador += ReglaCalidad("unidades", "int", minimo=1)
validador += ReglaCalidad("cupon", "str", obligatoria=False)

lote = [
    {"id_pedido": 5001, "cliente": "C-17", "importe": 89.9, "unidades": 2},
    {"id_pedido": 5002, "cliente": "C-03", "importe": "45,00", "unidades": 1},
    {"id_pedido": 5003, "importe": 12.5, "unidades": 0, "cupon": "BF26"},
    {"id_pedido": 5004, "cliente": "C-17", "importe": 230.0, "unidades": 4, "cupon": "BF26"},
    {"id_pedido": 5005, "cliente": "C-88", "importe": -5.0, "unidades": 1, "cupon": 10},
]

validador.procesar(lote)
print(validador)
print([r["id_pedido"] for r in validador.validos])
print(ReglaCalidad("importe", "float", minimo=0.01), ReglaCalidad("cupon", "str", obligatoria=False))