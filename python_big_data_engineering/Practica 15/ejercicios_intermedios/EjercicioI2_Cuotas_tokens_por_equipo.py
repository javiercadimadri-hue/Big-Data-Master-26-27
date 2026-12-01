class CuotaEquipo:
    peticiones_rechazadas=0
    def __init__(self,equipo,limite_tokens):
        self.equipo=equipo
        self.limite_tokens=limite_tokens
        self.__consumos=[]

    def consumido(self):
        total = 0
        # Desempaquetamos cada tupla en sus dos partes: caso_uso y tokens
        for caso_uso, tokens in self.__consumos:
            total += tokens
        return total

    def restante(self):
        restante=self.limite_tokens-self.consumido()
        return restante

    def registrar (self,caso_uso,tokens):
      # 1. Calculamos lo consumido hasta ahora llamando al método que ya hiciste
        total_actual = self.consumido()
        # 2. Comprobamos si con este nuevo consumo no nos pasamos del límite
        if total_actual + tokens <= self.limite_tokens:
            # 3. Guardamos la tupla (caso_uso, tokens) dentro de la lista privada
            self.__consumos.append((caso_uso, tokens))
            return True
        else:
            # 4. Si nos pasamos, sumamos 1 al contador global de peticiones rechazadas de la clase
            CuotaEquipo.peticiones_rechazadas += 1
            return False
    def porcentaje(self):
        # 1. Calculamos el porcentaje dividiendo lo consumido entre el límite total y multiplicando por 100.
        # Recordatorio: consumido() lleva paréntesis porque es un método que devuelve un número.
        calc_porcentaje = (self.consumido() * 100) / self.limite_tokens

        # 2. Redondeamos el resultado final a 1 decimal utilizando la función round() tal y como pide el enunciado.
        return round(calc_porcentaje, 1)

    def top_caso_uso(self):
            # 1. Si no hay ningún consumo registrado, devolvemos None directamente.
            if not self.__consumos:
                return None

            # 2. Creamos un diccionario vacío para sumar los tokens de cada caso de uso.
            # Las claves serán los nombres de los casos de uso y los valores los tokens totales sumados.
            acumulador = {}

            # 3. Recorremos todos los consumos de nuestra lista privada
            for caso_uso, tokens in self.__consumos:
                # Si el caso de uso ya está en el diccionario, le sumamos los nuevos tokens
                if caso_uso in acumulador:
                    acumulador[caso_uso] += tokens
                else:
                    # Si es la primera vez que aparece, lo inicializamos con sus tokens
                    acumulador[caso_uso] = tokens

            # 4. Una vez sumados todos, buscamos cuál es el caso de uso (clave) que tiene el valor máximo de tokens.
            # max() compara los diccionarios usando como criterio el valor asociado a cada clave (key=acumulador.get).
            caso_top = max(acumulador, key=acumulador.get)

            return caso_top

    def __bool__(self):
        # Devuelve True siempre que quede al menos 1 token disponible
        return self.restante() > 0

    def __lt__(self, otro):
        # Permite comparar dos objetos CuotaEquipo usando "<" basándose en su porcentaje consumido
        return self.porcentaje() < otro.porcentaje()
    
    def __str__(self):
            # 1. Obtenemos el porcentaje actual consumido gracias al método que ya hicimos antes
            porc = self.porcentaje()

            # 2. Calculamos cuántos '#' necesitamos: 1 por cada 10% consumido (redondeando hacia abajo con // 10)
            num_almohadillas = int(porc // 10)

            # 3. Calculamos cuántos puntos '.' necesitamos para completar los 10 caracteres de la barra
            num_puntos = 10 - num_almohadillas

            # 4. Construimos la barra visual uniendo los '#' y los '.' dentro de corchetes
            barra = f"[{'#' * num_almohadillas}{'.' * num_puntos}]"

            # 5. Formateamos el resultado final: 
            #    - {self.equipo:<10} alinea el nombre a la izquierda ocupando un ancho de 10 espacios.
            #    - {barra} inserta los corchetes con los símbolos.
            #    - {porc} % añade el porcentaje al final.
            return f"{self.equipo:<10} {barra} {porc} %"


marketing = CuotaEquipo("Marketing", 50_000)
legal = CuotaEquipo("Legal", 20_000)
soporte = CuotaEquipo("Soporte", 80_000)

marketing.registrar("copys campaña", 18_000)
marketing.registrar("traducciones", 9_000)
marketing.registrar("copys campaña", 5_000)
legal.registrar("resumen contratos", 15_000)
print(legal.registrar("resumen contratos", 6_000))
print(legal.registrar("cláusulas", 5_000))
soporte.registrar("respuestas tickets", 12_000)

panel = sorted([marketing, legal, soporte])
panel.reverse()
for cuota in panel:
    print(cuota)
print("Restante Legal:", legal.restante(), "| ¿Puede seguir?", bool(legal))
print("Top Marketing:", marketing.top_caso_uso())
print("Rechazadas en total:", CuotaEquipo.peticiones_rechazadas)
print(CuotaEquipo("I+D", 10_000).top_caso_uso())