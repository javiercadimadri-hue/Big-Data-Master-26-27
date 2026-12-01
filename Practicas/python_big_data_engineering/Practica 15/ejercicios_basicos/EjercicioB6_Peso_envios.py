# =====================================================================
# EJERCICIO B6 - Peso de los envíos de un almacén
# =====================================================================
class PesoEnvio:
    def __init__(self, gramos):
        # Si llega un valor negativo, se guarda 0 por seguridad
        self.gramos = max(0, gramos)

    def __add__(self, otro):
        # Sobrecarga '+': Suma los gramos de dos pesos y devuelve un objeto nuevo 'PesoEnvio'
        # Comprobamos por seguridad si sumamos con un número o con otro objeto PesoEnvio
        if isinstance(otro, PesoEnvio):
            return PesoEnvio(self.gramos + otro.gramos)
        return PesoEnvio(self.gramos + otro)

    def __eq__(self, otro):
        # Sobrecarga '==': Compara si dos pesos tienen los mismos gramos
        if not isinstance(otro, PesoEnvio):
            return False
        return self.gramos == otro.gramos

    def __lt__(self, otro):
        # Sobrecarga '<': Compara si un peso es menor que otro basándose en sus gramos.
        # Esto permite que funcionen de forma automática funciones como sorted() y max().
        if not isinstance(otro, PesoEnvio):
            return NotImplemented
        return self.gramos < otro.gramos

    def __str__(self):
        # Si el peso es de 1000 g o más, se muestra en kilos con 2 decimales (ej: "1.25 kg")
        if self.gramos >= 1000:
            kilos = self.gramos / 1000
            return f"{kilos:.2f} kg"
        # Si no, se muestra en gramos (ej: "850 g")
        return f"{self.gramos} g"

    def __repr__(self):
        # Representación oficial para depuración, ej: PesoEnvio(850)
        return f"PesoEnvio({self.gramos})"


# =====================================================================
# CÓDIGO DE PRUEBA (Validación oficial del ejercicio)
# =====================================================================
paquetes = [PesoEnvio(850), PesoEnvio(1250), PesoEnvio(400), PesoEnvio(-30), PesoEnvio(2300)]
print(paquetes[0] + paquetes[2])
print(paquetes[0] + paquetes[1])

pale = PesoEnvio(0)
for p in paquetes:
    pale = pale + p

print("Palé:", pale)
print(sorted(paquetes))
print("Más pesado:", max(paquetes))
print(PesoEnvio(1250) == paquetes[1], PesoEnvio(1250) is paquetes[1])