pedidos_a = [101, 102, 103]
pedidos_b = pedidos_a # Esto hace que sean el mismo objeto exactamente
pedidos_c = pedidos_a[:] #Esto mete todos los items de a a c pero no son el mismo objeto

pedidos_b.append(104) # Mete al final de la lista un 104
pedidos_c.append(999) # Mete al final de la lista un 999

print(pedidos_a)
print(pedidos_b)
print(pedidos_c)
print(pedidos_a is pedidos_b, pedidos_a is pedidos_c, pedidos_a == pedidos_b)
# hara print de True , False , False

