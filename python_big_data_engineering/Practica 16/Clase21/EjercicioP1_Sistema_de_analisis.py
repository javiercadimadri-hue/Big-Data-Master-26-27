class Envio:
    def __init__(self,envio_id,destino,peso):
        self.envio_id=envio_id
        self.destino=destino
        self.peso=peso

    def calcularcoste(self):
        return self.peso*2

    def mostrarinformacion(self):
        return f"Identificador: {self.envio_id} destino: {self.destino} peso: {self.peso}"
class EnvioNacional(Envio):
    def calcularcoste(self):
        return super().calcularcoste()

class EnvioInternacional(Envio):
    def calcularcoste(self):
        return super().calcularcoste()
    

class EnvioUrgente(Envio):
    def calcularcoste(self):
        return super().calcularcoste()


# Ejecuta este bloque después de definir las cuatro clases.
envios = [
    EnvioNacional("E01", "Madrid", 2),
    EnvioInternacional("E02", "París", 3),
    EnvioUrgente("E03", "Sevilla", 4),
    EnvioNacional("E04", "Valencia", 5),
    EnvioInternacional("E05", "Roma", 1),
    EnvioUrgente("E06", "Bilbao", 2),
    EnvioNacional("E07", "Málaga", 1),
]

envios_caros = [
    e.envio_id
    for e in envios
    if e.calcularcoste() >= 12
]

tipos_envios ={
    type(o).__name__
    for o in envios
}

coster_por_envio={
    e.envio_id:e.calcularcoste()
    for e in envios
}
def aplicar_operacion(funcion, valor):
    # Aplica la función que recibe como argumento al valor recibido
    return funcion(valor)
    pass

def redondear_euros(importe):
    return round(importe,2)

aplicar_operacion(redondear_euros, 12.345)

def crear_descuento(porcentaje):
    # Función interna que recibe el importe y aplica el porcentaje de descuento
    def aplicar(importe):
        return importe * (1 - porcentaje / 100)
    
    # Devuelve la función interna lista para ser usada
    return aplicar

# Comprobación exacta del ejemplo:
descontar_10 = crear_descuento(10)
print(descontar_10(100))  # Imprimirá 90.0
       
costes_con_descuento = {
    e.envio_id: aplicar_operacion(
        redondear_euros, 
        aplicar_operacion(crear_descuento(10), e.calcularcoste())
    )
    for e in envios
    if e.calcularcoste() >= 12
}

# =====================================================================
# PARTE E: Mostrar el informe final
# =====================================================================

print() # Espacio en blanco inicial

# 1. Coste calculado de cada envío
for e in envios:
    print(f"{e.envio_id}: {e.calcularcoste()} €")

print()

# 2. Identificadores de envíos_caros
print(f"Envíos caros: {envios_caros}")

print()

# 3. Modalidades de tipos_envio (ordenadas como pide el enunciado)
print(f"Tipos de envío: {sorted(tipos_envios)}")

print()

# 4. Diccionario costes_por_envio
print(f"Costes por envío: {coster_por_envio}")

print()

# 5. Diccionario costes_con_descuento
print(f"Costes con descuento: {costes_con_descuento}")