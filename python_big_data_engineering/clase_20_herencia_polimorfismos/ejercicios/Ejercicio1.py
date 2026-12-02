class Vehiculo:
    def __init__(self,marca,color,modelo):
        self.marca=marca
        self.color=color
        self.modelo=modelo
        pass
    def mostrartodo(self):
          print("Marca: ",self.marca)
          print("Color: ",self.color)
          print("modelo: ",self.modelo)
          print("----------------------------")
class coche(Vehiculo):
        pass
class moto(Vehiculo):
        pass
class camion(Vehiculo):
      pass

c1=coche("Ford","rojo","Mustang")
m1=moto("Kawasaki","negro","Ninja")
c2=camion("Ford","gris","F2000")
c1.mostrartodo()
m1.mostrartodo()
c2.mostrartodo()