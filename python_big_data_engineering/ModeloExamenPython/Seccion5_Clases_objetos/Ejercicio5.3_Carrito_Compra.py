"""
### Ejercicio 5.3 · Carrito de la compra (composición)

Usando la clase `Articulo` del ejercicio 5.1, crea una clase `Carrito` que **contenga** una lista de líneas de compra. Cada línea es una tupla `(articulo, cantidad)`.

- **Método `agregar(articulo, cantidad)`:** añade una línea al carrito.
- **Método `total()`:** devuelve el importe total del carrito.
- **Método `resumen()`:** muestra cada línea con el formato `3 x Balón de fútbol = 75.0 €` y, al final, el total.
"""


class Articulo:
    def __init__(self,nombre,precio,stock=0):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

class Carrito:
    def __init__(self): # No lo ponemos en el parentesis porque el carrito nace vacio
        self.lineas=[]

    def agregar(self,articulo,cantidad):
        self.lineas.append((articulo,cantidad)) # Ponemos otro parentesis para que se haga como tupla

    def total(self): 
        total = 0
        for articulo, cantidad in self.lineas: # Esto lo hacemos para desempaquetar la tupla
            total += articulo.precio * cantidad
        return total

    def resumen(self):
        for articulo, cantidad in self.lineas: # Esto lo hacemos para desempaquetar la tupla
            subtotal = articulo.precio * cantidad
            print(f"{cantidad} x {articulo.nombre} = {subtotal} €")
        print(f"TOTAL: {self.total()} €")

carrito = Carrito()
carrito.agregar(Articulo("Balón de fútbol", 25.0, 10), 3)
carrito.agregar(Articulo("Cinta de pádel", 9.5, 20), 2)
carrito.agregar(Articulo("Botella deportiva", 15.0, 5), 1)
carrito.resumen()