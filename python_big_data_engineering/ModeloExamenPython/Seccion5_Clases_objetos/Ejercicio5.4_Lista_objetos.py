"""
### Ejercicio 5.4 · Lista de objetos

Con la clase `Articulo` del ejercicio 5.1 y esta lista:

```python
catalogo = [
    Articulo("Esterilla", 30.0, 12),
    Articulo("Comba", 12.0, 0),
    Articulo("Bicicleta estática", 180.0, 3),
    Articulo("Mancuernas", 45.0, 0),
]
```

Resuelve cada apartado en **una sola línea**, usando comprehensions o `sorted()`:

1. Los nombres de los artículos sin stock.
2. Un diccionario `nombre → valor_inventario()`.
3. El catálogo ordenado por precio de menor a mayor. Muestra cada artículo con `print()`.

**Salida esperada**
"""

class Articulo:
    def __init__(self,nombre,precio,stock=0):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def valor_inventario(self):
        return self.precio*self.stock
    def __str__(self):
        return f"{self.nombre} | {self.precio} € | {self.stock} uds."

catalogo = [
    Articulo("Esterilla", 30.0, 12),
    Articulo("Comba", 12.0, 0),
    Articulo("Bicicleta estática", 180.0, 3),
    Articulo("Mancuernas", 45.0, 0),
]

nombre_articulo=[print(a.nombre)for a in catalogo]
diccionario={
    a.nombre:a.valor_inventario() for a in catalogo
}

ordenados = sorted(
    catalogo,
    key=lambda e: e.precio,
    reverse=True
)

for o in ordenados:
    print(o)