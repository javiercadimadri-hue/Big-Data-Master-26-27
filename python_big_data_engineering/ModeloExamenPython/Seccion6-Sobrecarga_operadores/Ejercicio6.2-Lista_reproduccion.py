class ListaReproduccion:
    def __init__(self,nombre,lista=[]):
        self.nombre=nombre
        self.lista=lista

    def __len__(self):
        return len(self.lista)

    def __contains__(self, item):
        return item in self.lista

    def __iadd__(self, other):
        self.lista.append(other)
        return self #Esto es imprescindible si no quieres uqe se pierda el valor.

    def __str__(self):
        return f"{self.nombre} ({len(self.lista)})"


viaje = ListaReproduccion("Viaje")
viaje += "Canción A"
viaje += "Canción B"
viaje += "Canción C"

print(viaje)
print(len(viaje))
print("Canción B" in viaje)
print("Canción Z" in viaje)