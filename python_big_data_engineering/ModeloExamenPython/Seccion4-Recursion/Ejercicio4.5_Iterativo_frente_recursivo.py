def ahorro_recursivo(capital,anios):
    if anios==0:
        return capital
    else:
        return ahorro_recursivo(capital*1.02,anios-1)

def ahorro_iterativo(capital,anios):
    for _ in range(anios):
        capital*=1.02
    return capital

print(round(ahorro_iterativo(1000, 5), 2))  # 1104.08
print(round(ahorro_recursivo(1000, 5), 2))  # 1104.08