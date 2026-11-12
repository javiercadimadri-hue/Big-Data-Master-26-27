from functools import reduce

# Datos iniciales (no deben modificarse)
pedidos = [
    {"pedido_id": "P001", "cliente": "Ana", "importe": 120.0, "estado": "completado"},
    {"pedido_id": "P002", "cliente": "Luis", "importe": 80.0, "estado": "pendiente"},
    {"pedido_id": "P003", "cliente": "Marta", "importe": 250.0, "estado": "completado"},
    {"pedido_id": "P004", "cliente": "Pedro", "importe": 60.0, "estado": "cancelado"},
    {"pedido_id": "P005", "cliente": "Lucía", "importe": 150.0, "estado": "completado"},
]

# 1. Filtrado con filter() y lambda: Solo pedidos "completado"
pedidos_completados = list(
    filter(lambda p: p["estado"] == "completado", pedidos)
)

# 2. Transformación con map() y lambda: Añadir IVA (21%) y redondear a 2 decimales
# Creamos un nuevo diccionario para no modificar los originales
# Esto lo que hace es recorrer pedidos completados transformando cada pedido en p
# Despues hace un diccionario pero con el IVA

pedidos_transformados = list(
    map(
        lambda p: {
            "pedido_id": p["pedido_id"],
            "cliente": p["cliente"],
            "importe_final": round(p["importe"] * 1.21, 2)
        },
        pedidos_completados
    )
)

# 3. Acumulación con reduce(): Suma total de los importe_final de los completados
# Aqui el acumulador es el numero final y la p es pedidops transformados y lo que hace es ir sumandolos.
facturacion_total = reduce(
    lambda acumulador, p: acumulador + p["importe_final"],
    pedidos_transformados,
    0.0
)

# 4. Función lambda independiente para clasificar ("Alto" si >= 200, "Normal" en caso contrario)
# Esta si esta esperando un valor porque no tiene ningun valor al final , importe sera un valor que le atribuiremos cuando ejecutemos la funcion
clasificar_importe = lambda importe: "Alto" if importe >= 200 else "Normal"

# Aplicamos la función a los importes finales mediante map()
clasificaciones = list(
    map(lambda p: clasificar_importe(p["importe_final"]), pedidos_transformados)
)


# =====================================================================
# 5. Presentación del informe final
# =====================================================================

print("--- 1. Pedidos completados ---")
for p in pedidos_completados:
    print(p)

print("\n--- 2. Pedidos transformados (con IVA) ---")
for p in pedidos_transformados:
    print(p)

print("\n--- 3. Clasificaciones ---")
print(clasificaciones)

print(f"\n--- 4. Facturación total ---")
print(f"{facturacion_total:.2f} €")