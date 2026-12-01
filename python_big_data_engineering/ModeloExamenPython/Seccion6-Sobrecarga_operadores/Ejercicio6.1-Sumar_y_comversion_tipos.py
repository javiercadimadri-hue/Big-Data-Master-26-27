class Importe:
    def __init__(self,cantidad):
        self.cantidad=cantidad

    def __add__(self, other):
       i=Importe(self.cantidad+other.cantidad)
       return i

    def __eq__(self, otro):
        return self.cantidad==otro.cantidad

    def __lt__(self, otro):
        return self.cantidad < otro.cantidad

    def __gt__(self, otro):
        return self.cantidad > otro.cantidad

    def __str__(self):
       return f"{self.cantidad:.2f} €"

    def __float__(self):
        return float(self.cantidad)

a = Importe(19.99)
b = Importe(5.01)
c = Importe(25)

total = a + b
print(total)
print(total == c)
print(a < b)
print(float(a) * 2)