def total_gastos(gastos):
    # 1. CASO BASE: cuando la lista se queda vacía, frena y devuelve 0 (elemento neutro de la suma)
    if len(gastos) == 0:
        return 0

    # 2. PASO RECURSIVO: primer elemento (gastos[0]) + suma del resto de la lista (gastos[1:])
    return gastos[0] + total_gastos(gastos[1:])

print(total_gastos([12.5, 30, 7.5, 50]))  # 100.0
print(total_gastos([]))                   # 0