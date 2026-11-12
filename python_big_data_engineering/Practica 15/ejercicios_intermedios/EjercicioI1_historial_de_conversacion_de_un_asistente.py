# ==========================================
# CLASE MENSAJE: Representa cada mensaje individual
# ==========================================
class Mensaje:
    # Atributo de clase: una tupla inmutable con los roles permitidos en el chat.
    # Al ser un atributo de clase, lo comparten todos los mensajes que creamos.
    ROLES_VALIDOS = ("system", "user", "assistant")

    def __init__(self, rol, contenido):
        # Constructor: guarda el rol (quién habla) y el texto (el contenido)
        self.rol = rol
        self.contenido = contenido

    def tokens(self):
        # Estimación sencilla de tokens: contamos cuántas palabras tiene el contenido
        # .split() separa el texto por espacios, y len() cuenta cuántas partes hay.
        return len(self.contenido.split(" "))

    def a_dict(self):
        # Devuelve la información del mensaje formateada como un diccionario de Python,
        # que es exactamente el formato que exigen las API de los LLMs.
        return {"role": self.rol, "content": self.contenido}

    def __str__(self):
        # Método mágico para que, al imprimir un mensaje, salga bonito con su rol entre corchetes.
        # Ejemplo: "[user] Quiero dar un parte de mi coche"
        return f"[{self.rol}] {self.contenido}"


# ==========================================
# CLASE CONVERSACION: Gestiona la lista de mensajes y los límites
# ==========================================
class Conversacion:
    def __init__(self, max_tokens):
        # Constructor: recibe el límite máximo de tokens permitidos en la ventana de contexto
        self.max_tokens = max_tokens
        # Creamos una lista privada (__mensajes) vacía para ir guardando el historial de chat
        self.__mensajes = []

    def agregar(self, rol, contenido):
        # 1. Comprobamos si el rol introducido está permitido en la tupla de la clase Mensaje
        if rol not in Mensaje.ROLES_VALIDOS:
            return False  # Si el rol es inválido, rechaza el mensaje y devuelve False
        else:
            # 2. Si es válido, creamos el objeto Mensaje
            m = Mensaje(rol, contenido)
            # 3. Lo añadimos a nuestra lista privada de mensajes
            self.__mensajes.append(m)
            # 4. Llamamos al método interno para recortar si nos pasamos de los tokens máximos
            self._recortar()
            return True  # Todo ha ido bien, devuelve True

    def __iadd__(self, tupla):
        # Método mágico para que funcione el operador "+=" (ej: conv += ("user", "hola"))
        # Recibe una tupla con (rol, contenido) y la desempaqueta en dos variables
        rol, contenido = tupla
        # Reutilizamos nuestro método agregar para meterlo en la conversación
        self.agregar(rol, contenido)
        # Devuelve self obligatoriamente para que se puedan encadenar varios "+=" seguidos
        return self

    def tokens_totales(self):
        # Recorre todos los mensajes acumulados sumando los tokens de cada uno
        total = 0
        for a in self.__mensajes:
            total += a.tokens()  # Llama al método tokens() de cada objeto Mensaje
        return total

    def _recortar(self):
        # Método interno: mientras los tokens totales superen el límite permitido (max_tokens)...
        while self.tokens_totales() > self.max_tokens:
            # ...recorre los mensajes buscando el más antiguo...
            for m in self.__mensajes:
                # ...EXCEPTO si el rol es "system" (el system de sistema nunca se borra).
                if m.rol != "system":
                    self.__mensajes.remove(m)  # Borra ese mensaje antiguo
                    break  # Rompe el bucle para recalcular desde el principio con el while

    def __len__(self):
        # Método mágico para que funcione la función len(conv). Devuelve cuántos mensajes hay.
        return len(self.__mensajes)

    def para_api(self):
        # Devuelve una lista de diccionarios con todos los mensajes de la conversación,
        # llamando al método a_dict() de cada mensaje individual mediante una lista por comprensión.
        return [m.a_dict() for m in self.__mensajes]

    def __contains__(self, palabra):
        # Método mágico para que funcione el operador "in" (ej: "coche" in conv).
        # Recorre los mensajes buscando si la palabra aparece en el contenido (sin importar mayúsculas).
        for m in self.__mensajes:
            if palabra.lower() in m.contenido.lower():
                return True  # Si la encuentra en alguno, devuelve True y termina
        return False  # Si revisa todos y no está, devuelve False

    def __str__(self):
        # Método mágico para imprimir toda la conversación de golpe (un mensaje por línea).
        texto_conversacion = ""
        for m in self.__mensajes:
            # Convierte cada mensaje en texto (llamando al __str__ del Mensaje) y añade un salto de línea (\n)
            texto_conversacion += str(m) + "\n"
        # .strip() limpia los espacios o saltos de línea sobrantes al final del todo
        return texto_conversacion.strip()


# ==========================================
# CÓDIGO DE PRUEBA (Validación del ejercicio)
# ==========================================
conv = Conversacion(max_tokens=30)
conv += ("system", "Eres el asistente de siniestros de Seguros Brisamar")
conv += ("user", "Quiero dar un parte de mi coche")
conv += ("assistant", "Claro, ¿cuál es la matrícula del vehículo?")
print(conv.agregar("cliente", "Hola"))  # Debería dar False porque "cliente" no es un rol válido
print(len(conv), conv.tokens_totales())
conv += ("user", "Es la 4821 KLM y el golpe fue en un parking")
print(len(conv), conv.tokens_totales())
print(conv)
print("matrícula" in conv, "COCHE" in conv)
print(conv.para_api()[0])