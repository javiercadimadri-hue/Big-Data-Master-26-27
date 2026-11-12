"""
Sección 9 · Ejercicio integrador: restaurante de comida a domicilio

Un restaurante quiere un pequeño programa para analizar los pedidos del día.
Este ejercicio combina clases, herencia, polimorfismo, comprehensions,
programación funcional y recursión.

Parte A. Jerarquía de clases
1. Crea una superclase Plato con nombre y precio, un método precio_final() que
   devuelva el precio y un método __str__ con el formato "Nombre - 12.50 €",
   usando precio_final().
2. Crea estas subclases:
   - PlatoVegano: tiene un 10 % de descuento sobre su precio;
   - PlatoGourmet: tiene un recargo fijo de 3 €.

Parte B. Datos del día
Lista de diccionarios con "cliente", "plato" y "unidades".

Parte C. Comprehensions
1. Una lista con el importe de cada pedido (precio_final() × unidades), redondeado a 2 decimales.
2. Un set con los clientes distintos, ordenado alfabéticamente al mostrarlo.
3. Un diccionario nombre del plato -> precio final de todos los platos.

Parte D. Programación funcional
1. Con filter(), obtén los pedidos de platos veganos. Muestra el nombre del plato. Pista: isinstance().
2. Con map() y reduce(), calcula la facturación total del día.
3. Crea una función crear_filtro_minimo(minimo) que devuelva otra función. Úsala para
   obtener los pedidos cuyo importe sea igual o superior a 20 € y muestra el nombre del cliente.

Parte E. Recursión
Escribe una función recursiva contar_unidades(pedidos) que devuelva el total de
unidades vendidas, sin usar bucles.

Parte F. Informe final
Muestra el informe completo con el formato especificado.
"""

from functools import reduce


# ==============================================================================
# PARTE A: JERARQUÍA DE CLASES (POO, HERENCIA Y POLIMORFISMO)
# ==============================================================================
class Plato:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def precio_final(self):
        # En un plato normal no hay descuentos ni recargos
        return self.precio

    def __str__(self):
        # POLIMORFISMO: Al llamar a self.precio_final() dentro de __str__,
        # Python ejecutará automáticamente la versión sobrescrita de cada subclase
        # sin tener que reescribir __str__ en PlatoVegano ni en PlatoGourmet.
        return f"{self.nombre} - {self.precio_final():.2f} €"


class PlatoVegano(Plato):
    # No necesita __init__ porque usa exactamente los mismos atributos que Plato

    def precio_final(self):
        # Reutilizamos el precio base del padre con super() y aplicamos 10 % de descuento
        return super().precio_final() * 0.90


class PlatoGourmet(Plato):
    def precio_final(self):
        # Reutilizamos el precio base del padre con super() y sumamos 3 € fijos
        return super().precio_final() + 3


# ==============================================================================
# PARTE B: DATOS DEL DÍA (COMPOSICIÓN CON DICCIONARIOS Y OBJETOS)
# ==============================================================================
pedidos = [
    {"cliente": "Ana",   "plato": PlatoVegano("Ensalada quinoa", 11.0),  "unidades": 2},
    {"cliente": "Luis",  "plato": Plato("Hamburguesa", 9.5),             "unidades": 1},
    {"cliente": "Marta", "plato": PlatoGourmet("Risotto trufa", 18.0),   "unidades": 1},
    {"cliente": "Ana",   "plato": Plato("Pizza margarita", 10.0),        "unidades": 3},
    {"cliente": "Pablo", "plato": PlatoVegano("Curry garbanzos", 12.0),  "unidades": 1},
]


# ==============================================================================
# PARTE C: COMPREHENSIONS (LIST, SET Y DICT COMPREHENSION)
# ==============================================================================
# 1. List comprehension: transforma cada diccionario en su importe redondeado
importes_pedido = [
    round(p["plato"].precio_final() * p["unidades"], 2)
    for p in pedidos
]

# 2. Set comprehension: las llaves {} sin ':' crean un conjunto (elimina duplicados).
#    Como los sets no tienen orden, al mostrarlo aplicamos sorted().
clientes_distintos = {p["cliente"] for p in pedidos}

# 3. Dict comprehension: las llaves {} con 'clave: valor' construyen el mapa de precios
precios_finales = {
    p["plato"].nombre: round(p["plato"].precio_final(), 2)
    for p in pedidos
}


# ==============================================================================
# PARTE D: PROGRAMACIÓN FUNCIONAL (FILTER, MAP, REDUCE Y CLAUSURAS)
# ==============================================================================
# 1. filter(funcion_booleana, iterable): conserva solo los pedidos cuyo plato sea
#    instancia de PlatoVegano (o de alguna posible subclase suya).
pedidos_veganos = list(
    filter(lambda p: isinstance(p["plato"], PlatoVegano), pedidos)
)
nombres_veganos = [p["plato"].nombre for p in pedidos_veganos]

# 2. map() transforma cada pedido en su importe; reduce() los va acumulando en un
#    único valor (acc = acumulado, importe = elemento actual, 0 = valor inicial).
importes_map = map(lambda p: p["plato"].precio_final() * p["unidades"], pedidos)
facturacion_total = round(reduce(lambda acc, importe: acc + importe, importes_map, 0), 2)


# 3. Función de orden superior / Clausura (closure):
#    Recibe 'minimo' y fabrica una función interna que "recuerda" ese valor
#    incluso después de que crear_filtro_minimo haya terminado de ejecutarse.
def crear_filtro_minimo(minimo):
    def cumple_minimo(pedido):
        importe = pedido["plato"].precio_final() * pedido["unidades"]
        return importe >= minimo
    return cumple_minimo


filtro_20 = crear_filtro_minimo(20)
pedidos_20_o_mas = list(filter(filtro_20, pedidos)) #Cuando pasas filtro_20 sin paréntesis dentro de filter(filtro_20, pedidos), 
#le estás entregando a filter la referencia a la función para que sea el propio filter quien la llame automáticamente
clientes_20_o_mas = [p["cliente"] for p in pedidos_20_o_mas]


# ==============================================================================
# PARTE E: RECURSIÓN (SIN BUCLES)
# ==============================================================================
def contar_unidades(lista_pedidos):
    # CASO BASE: si la lista está vacía, aporta 0 unidades y frena las llamadas
    if not lista_pedidos:
        return 0
    # CASO RECURSIVO: sumamos las unidades del primer pedido (cabecera)
    # más el resultado de contar el resto de la lista (cola: lista_pedidos[1:])
    return lista_pedidos[0]["unidades"] + contar_unidades(lista_pedidos[1:])


# ==============================================================================
# PARTE F: INFORME FINAL
# ==============================================================================
print("=== CARTA DEL DÍA ===")
for p in pedidos:
    # Al imprimir el objeto plato, Python invoca automáticamente Plato.__str__()
    print(p["plato"])

print()
print(f"Importes por pedido: {importes_pedido}")
print(f"Clientes distintos: {sorted(clientes_distintos)}")
print(f"Precios finales: {precios_finales}")
print(f"Platos veganos pedidos: {nombres_veganos}")
print(f"Facturación total: {facturacion_total} €")
print(f"Pedidos de 20 € o más: {clientes_20_o_mas}")
print(f"Unidades vendidas: {contar_unidades(pedidos)}")