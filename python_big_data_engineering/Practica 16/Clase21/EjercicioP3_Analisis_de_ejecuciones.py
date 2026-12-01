from functools import reduce
ejecuciones = [
    {"pipeline": "ventas", "duracion_min": 18, "registros": 12000, "estado": "ok"},
    {"pipeline": "clientes", "duracion_min": 32, "registros": 8000, "estado": "ok"},
    {"pipeline": "inventario", "duracion_min": 12, "registros": 0, "estado": "error"},
    {"pipeline": "facturas", "duracion_min": 45, "registros": 15000, "estado": "ok"},
    {"pipeline": "devoluciones", "duracion_min": 26, "registros": 4000, "estado": "ok"},
    {"pipeline": "proveedores", "duracion_min": 15, "registros": 0, "estado": "error"},
]

exitosas=list(filter(lambda f: f["estado"]=="ok" , ejecuciones))

lentas=list(filter(lambda e: e["duracion_min"]>25 ,exitosas))

transformacion=list(
    map(
    lambda e:{
    "pipeline":e["pipeline"],
    "duracion_min":e["duracion_min"],
    "duracion_seg":e["duracion_min"]*60,
    "registros":e["registros"]
             }
,ejecuciones)
)

# 4. Total de registros procesados (sumando la clave 'registros' de cada ejecución exitosa)
total_registros = reduce(
    lambda acumulador, p: acumulador + p["registros"],
    exitosas,
    0
)

tiempo_total = reduce(
    lambda acumulador, p:acumulador + p["duracion_min"],
    exitosas,
    0
)
#Esto lo que hace es ordenar la lista de existosas a traves de duracion min 
# y el reverse es true porque tierne que ser de mayor a menor y por defecto es de menor a mayor
pipelines_ordenados = sorted(
    exitosas,
    key=lambda e: e["duracion_min"],
    reverse=True
)

nombres_ordenados = list(
    map(lambda n: n["pipeline"], pipelines_ordenados)
)

# --- 7. INFORME FINAL ---
print(f"Número de ejecuciones exitosas: {len(exitosas)}")
print(f"Pipelines lentos: {lentas}")
print(f"Lista transformada: {transformacion}")
print(f"Total de registros: {total_registros}")
print(f"Tiempo total acumulado (min): {tiempo_total}")
print(f"Pipelines ordenados por duración: {nombres_ordenados}")