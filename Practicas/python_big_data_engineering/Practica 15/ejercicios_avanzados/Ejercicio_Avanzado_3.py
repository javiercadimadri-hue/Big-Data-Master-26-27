class ConjuntoDatos:
    """
    Gestiona un conjunto de datos bidimensionales (x, y) con nombres descriptivos.
    """
    def __init__(self, x, y, nombre_x="x", nombre_y="y"):
        self.x = list(x)
        self.y = list(y)
        self.nombre_x = nombre_x
        self.nombre_y = nombre_y

    def __len__(self):
        """Devuelve el número de observaciones (muestras)."""
        return len(self.x)

    def dividir(self, proporcion_train=0.75):
        """
        Divide el conjunto en dos objetos ConjuntoDatos nuevos (train y test).
        Las primeras int(len * proporcion) van a train y el resto a test (sin desordenar).
        """
        n_train = int(len(self) * proporcion_train)
        
        x_train, y_train = self.x[:n_train], self.y[:n_train]
        x_test, y_test = self.x[n_train:], self.y[n_train:]
        
        train = ConjuntoDatos(x_train, y_train, self.nombre_x, self.nombre_y)
        test = ConjuntoDatos(x_test, y_test, self.nombre_x, self.nombre_y)
        
        return train, test

    def __repr__(self):
        """Representación en cadena oficial del conjunto de datos."""
        return f"ConjuntoDatos({self.nombre_x} -> {self.nombre_y}, n={len(self)})"


class RegresionLinealSimple:
    """
    Implementa un modelo de regresión lineal simple desde cero usando mínimos cuadrados.
    """
    modelos_entrenados = 0  # Atributo de clase para contar los modelos entrenados

    def __init__(self):
        self.pendiente = None
        self.intercepto = None

    def entrenar(self, datos):
        """
        Calcula la pendiente y el intercepto usando las fórmulas de mínimos cuadrados,
        incrementa el contador de modelos entrenados y devuelve self.
        """
        x = datos.x
        y = datos.y
        n = len(datos)

        # Medias de x e y
        media_x = sum(x) / n
        media_y = sum(y) / n

        # Fórmula de la pendiente: m = sum((x_i - x_mean) * (y_i - y_mean)) / sum((x_i - x_mean)^2)
        numerador = sum((x[i] - media_x) * (y[i] - media_y) for i in range(n))
        denominador = sum((x[i] - media_x) ** 2 for i in range(n))

        if denominador == 0:
            self.pendiente = 0.0
        else:
            self.pendiente = numerador / denominador

        # Fórmula del intercepto: b = y_mean - m * x_mean
        self.intercepto = media_y - self.pendiente * media_x

        # Incrementamos el contador global de modelos entrenados
        RegresionLinealSimple.modelos_entrenados += 1

        return self

    def predecir(self, x):
        """
        Predice el valor de y para un número o una lista de números x.
        Redondea a 2 decimales y comprueba el tipo con type(x).__name__.
        """
        if not self:
            raise ValueError("El modelo no está entrenado.")

        tipo = type(x).__name__

        if tipo in ("int", "float"):
            pred = self.pendiente * x + self.intercepto
            return round(pred, 2)
        elif tipo in ("list", "tuple"):
            return [round(self.pendiente * val + self.intercepto, 2) for val in x]
        else:
            # Comprobación general por si se pasa un objeto ConjuntoDatos en test.x
            try:
                iter(x)
                return [round(self.pendiente * val + self.intercepto, 2) for val in x]
            except TypeError:
                pred = self.pendiente * float(x) + self.intercepto
                return round(pred, 2)

    def r2(self, datos):
        """Calcula el coeficiente de determinación R² (redondeado a 3 decimales)."""
        y_real = datos.y
        media_y = sum(y_real) / len(y_real)
        y_pred = self.predecir(datos.x)

        # SS_res = suma((y_i - y_pred_i)^2)
        ss_res = sum((y_real[i] - y_pred[i]) ** 2 for i in range(len(y_real)))
        # SS_tot = suma((y_i - y_mean)^2)
        ss_tot = sum((y_real[i] - media_y) ** 2 for i in range(len(y_real)))

        if ss_tot == 0:
            return 1.0

        r2_val = 1 - (ss_res / ss_tot)
        return round(r2_val, 3)

    def mae(self, datos):
        """Calcula el Error Absoluto Medio - MAE (redondeado a 3 decimales)."""
        y_real = datos.y
        y_pred = self.predecir(datos.x)
        n = len(y_real)

        # MAE = suma(|y_i - y_pred_i|) / n
        suma_errores = sum(abs(y_real[i] - y_pred[i]) for i in range(n))
        mae_val = suma_errores / n
        return round(mae_val, 3)

    def __bool__(self):
        """Devuelve True si el modelo está entrenado (tiene pendiente e intercepto)."""
        return self.pendiente is not None and self.intercepto is not None

    def __str__(self):
        """Devuelve la representación en cadena con los coeficientes o mensaje de no entrenado."""
        if not self:
            return "Modelo sin entrenar"
        return f"altas = {round(self.intercepto, 2)} + inversion_k€ * {round(self.pendiente, 2)} (2 decimales)"


# =====================================================================
# CÓDIGO DE PRUEBA PROVISTO
# =====================================================================

inversion = [2.0, 3.5, 1.0, 4.0, 5.5, 3.0, 6.0, 2.5, 4.5, 7.0, 5.0, 1.5]
altas = [68, 95, 49, 112, 133, 88, 150, 74, 120, 162, 128, 60]

datos = ConjuntoDatos(inversion, altas, "inversion_k€", "altas")
train, test = datos.dividir(0.75)
print(datos, train, test)

modelo = RegresionLinealSimple()
print(modelo, bool(modelo))

modelo.entrenar(train)
print(modelo, bool(modelo))

print(f"R² train: {modelo.r2(train)} | R² test: {modelo.r2(test)}")
print(f"MAE test: {modelo.mae(test)} altas")
print(f"Predicción test: {modelo.predecir(test.x)} | real: {test.y}")
print(f"¿Y si invertimos 8 k€?", modelo.predecir(8.0))

completo = RegresionLinealSimple().entrenar(datos)
print(completo, "| modelos entrenados:", RegresionLinealSimple.modelos_entrenados)
