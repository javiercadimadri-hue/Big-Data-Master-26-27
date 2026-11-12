# =====================================================================
# EJERCICIO I6 - Precios en varias divisas
# =====================================================================
class Precio:
    # Atributo de clase: Define cuántos euros vale 1 unidad de cada divisa
    TASAS_A_EUR = {"EUR": 1.0, "USD": 0.92, "GBP": 1.17}

    def __init__(self, cantidad, divisa="EUR"):
        self.cantidad = round(float(cantidad), 2)  # La cantidad se guarda redondeada a 2 decimales
        self.divisa = divisa.upper()               # Guardamos la divisa en mayúsculas por seguridad

    def en_euros(self):
        # Convierte el precio actual a euros usando la tasa de cambio correspondiente (sin redondear aquí)
        tasa = Precio.TASAS_A_EUR[self.divisa]
        return self.cantidad * tasa

    def convertir_a(self, nueva_divisa):
        # 1. Primero pasamos el precio actual a euros
        euros = self.en_euros()
        
        # 2. Obtenemos la tasa de la nueva divisa objetivo
        tasa_destino = Precio.TASAS_A_EUR[nueva_divisa.upper()]
        
        # 3. Calculamos la nueva cantidad dividiendo los euros entre la tasa de destino y redondeamos a 2 decimales
        nueva_cantidad = round(euros / tasa_destino, 2)
        
        # 4. Devolvemos un NUEVO objeto Precio con la cantidad convertida y la nueva divisa
        return Precio(nueva_cantidad, nueva_divisa)

    def __add__(self, otro):
        # Operador '+': Suma dos precios. El enunciado exige que el resultado esté en la divisa del primero (self).
        # Convertimos el segundo precio a la divisa del primero, sumamos cantidades y devolvemos un nuevo Precio.
        otro_convertido = otro.convertir_a(self.divisa)
        suma_cantidades = round(self.cantidad + otro_convertido.cantidad, 2)
        return Precio(suma_cantidades, self.divisa)

    def __mul__(self, numero):
        # Operador '*': Multiplica un precio por un número (por ejemplo, cable * 3).
        # Multiplicamos la cantidad, redondeamos a 2 decimales y mantenemos la misma divisa.
        nueva_cantidad = round(self.cantidad * numero, 2)
        return Precio(nueva_cantidad, self.divisa)

    def __eq__(self, otro):
        # Operador '==': Compara si dos precios son iguales basándose en su valor EN EUROS (redondeado a 2 decimales).
        if not isinstance(otro, Precio):
            return False
        return round(self.en_euros(), 2) == round(otro.en_euros(), 2)

    def __lt__(self, otro):
        # Operador '<': Compara si un precio es menor que otro basándose en su valor EN EUROS.
        # Esto es vital para que funcionen funciones como min() y max() en listas de precios.
        return self.en_euros() < otro.en_euros()

    def __float__(self):
        # Conversión a float: Devuelve el valor en euros redondeado a 2 decimales cuando se usa float(precio).
        return round(self.en_euros(), 2)

    @classmethod
    def actualizar_tasa(cls, divisa, tasa):
        # Método de clase (@classmethod): Permite modificar o añadir una tasa de cambio global en el diccionario.
        cls.TASAS_A_EUR[divisa.upper()] = tasa

    def __str__(self):
        # Representación en texto: Muestra la cantidad con 2 decimales seguida de un espacio y la divisa (ej: "12.50 USD").
        return f"{self.cantidad:.2f} {self.divisa}"


# =====================================================================
# CÓDIGO DE PRUEBA (Validación oficial del ejercicio)
# =====================================================================
auriculares = Precio(59.90)
cable = Precio(12.50, "USD")
funda = Precio(15, "GBP")

print(auriculares + cable)
print(cable + auriculares)
print(funda.convertir_a("EUR"), funda.convertir_a("USD"))
print(cable * 3)
print(Precio(9.20) == Precio(10, "USD"), Precio(9.20) is Precio(10, "USD"))

catalogo = [auriculares, cable, funda]
print("Más barato:", min(catalogo), "| Más caro:", max(catalogo))
print("Total en EUR:", round(sum([float(p) for p in catalogo]), 2))

Precio.actualizar_tasa("USD", 0.95)
print(cable.convertir_a("EUR"), float(cable))