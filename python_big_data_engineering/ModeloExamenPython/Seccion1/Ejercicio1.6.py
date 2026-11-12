class Tarjeta:
    def __init__(self):
        self.titular = "Ana"
        self._saldo = 500
        self.__pin = 1234

t = Tarjeta()
print(t.titular)        # Línea A Ana
print(t._saldo)         # Línea B 500
print(t._Tarjeta__pin)  # Línea C
print(t.__pin)          # Línea D