precios = [8.50, 12.00, 3.20, 45.90, 19.99, 7.00]
preciosconiva=[round(p*1.21,2) for p in precios if p > 10]

for p in preciosconiva:
    print(p)