class Vehiculo:
    def __init__(self,matricula,kilometros):
        self.matricula=matricula
        self.kilometros=kilometros

    def peaje(self):
        devolucion=0
        devolucion=self.kilometros*0.10
        return float(devolucion)

class Moto(Vehiculo):
    def peaje(self):
        devolucion=0
        devolucion=self.kilometros*0.05
        return float(devolucion)

class Camion(Vehiculo):

    def __init__(self, matricula, kilometros,ejes):
        self.ejes=ejes
        super().__init__(matricula, kilometros)
    
    def peaje(self):
        return super().peaje()+(2*self.ejes)

vehiculos = [
    Vehiculo("1234-ABC", 100),
    Moto("5678-DEF", 100),
    Camion("9012-GHI", 100, 4),
]


acumulado=0
for v in vehiculos:
    importe= round(v.peaje(),2)
    print(f"{v.matricula} -> {importe} €")
    acumulado+=importe
print(f"Total acumulado: ",acumulado)