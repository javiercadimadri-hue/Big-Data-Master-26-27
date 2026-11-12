"""
## Sección 5. Clases y objetos

### Ejercicio 5.1 · Artículos de una tienda de deportes

Crea una clase `Articulo` con:

- **Atributos de instancia:** `nombre`, `precio` y `stock`. El `stock` tiene valor por defecto 0.
- **Método `valor_inventario()`:** devuelve el precio multiplicado por el stock.
- **Método `vender(cantidad)`:**
    - si hay stock suficiente, lo resta y devuelve `True`;
    - si no lo hay, no cambia nada y devuelve `False`.
- **Método `reponer(cantidad)`:** suma unidades al stock.
- **Método `__str__`:** devuelve un texto como `Balón de fútbol | 25.0 € | 10 uds`
"""

class Articulo:
    def __init__(self,nombre,precio,stock=0):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
    def valor_inventario(self):
        return self.precio*self.stock

    def vender(self,cantidad):
        if self.stock<cantidad:
            return False
        else:
            self.stock=self.stock-cantidad
            return True
        
    def reponer(self,cantidad):
        self.stock+=cantidad
        return f"El stock actual es: {self.stock}"

    def __str__(self):
        return f"{self.nombre} | {self.precio} | {self.stock} uds."

a1 = Articulo("Balón de fútbol", 25.0, 10)
a2 = Articulo("Cinta de pádel", 9.5)

print(a1)
print(a2)
print(a1.vender(3))
print(a2.vender(1))
a2.reponer(20)
print(a1)
print(a2)
print(a1.valor_inventario(), a2.valor_inventario())