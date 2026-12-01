class Vehiculo:

  def __init__(self, referencia, nombre, pvp, descripcion, color, marca, modelo):
    self.referencia = referencia
    self.nombre = nombre
    self.pvp = pvp
    self.descripcion = descripcion
    self.color = color
    self.marca = marca
    self.modelo = modelo

  def __str__(self):
    return (
        f"REFERENCIA   {self.referencia}\n"
        f"NOMBRE       {self.nombre}\n"
        f"PVP          {self.pvp}\n"
        f"DESCRIPCIÓN  {self.descripcion}\n"
        f"COLOR        {self.color}\n"
        f"MARCA        {self.marca}\n"
        f"MODELO       {self.modelo}"
    )


class Coche(Vehiculo):
  pass


class Moto(Vehiculo):
  pass


class Camion(Vehiculo):
  pass


# Creación de objetos usando el constructor
coche = Coche(2037, "Turismo Compacto", 18000, "Coche urbano de 5 puertas", "Blanco", "Peugeot", "208")
print(coche)
print()

moto = Moto(2038, "Motocicleta Naked", 7500, "Moto de media cilindrada", "Negro", "Yamaha", "MT-07")
print(moto)
print()

camion = Camion(2039, "Camión de Carga", 90000, "Vehículo pesado de transporte", "Rojo", "Volvo", "FH16")
print(camion)