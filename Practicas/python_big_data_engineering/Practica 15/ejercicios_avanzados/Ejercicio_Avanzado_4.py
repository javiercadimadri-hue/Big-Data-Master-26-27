import math

class Documento:
    """
    Representa un documento de política interna con su ID, título y texto.
    """
    STOPWORDS = {"el", "la", "los", "las", "de", "del", "en", "y", "a", "un", "una", "por", "para", "con", "que", "se", "al", "es", "lo", "al", "tengo", "hay", "cuántos", "cuántas", "cuál", "cómo"}

    def __init__(self, id_doc, titulo, texto):
        self.id_doc = id_doc
        self.titulo = titulo
        self.texto = texto

    def terminos(self):
        """
        Devuelve un diccionario {palabra: frecuencia} del texto en minúsculas,
        quitando los signos de puntuación y las stopwords.
        """
        # Limpiamos signos de puntuación básicos y convertimos a minúsculas
        texto_limpio = self.texto.lower()
        for signo in ".,;:?¡!()":
            texto_limpio = texto_limpio.replace(signo, "")
        
        palabras = texto_limpio.split()
        frecuencias = {}
        
        for palabra in palabras:
            if palabra not in self.STOPWORDS:
                frecuencias[palabra] = frecuencias.get(palabra, 0) + 1
                
        return frecuencias

    def __repr__(self):
        return f"Documento({self.id_doc}: {self.titulo})"


class IndiceDocumental:
    """
    Gestiona una colección de documentos y permite buscar en ellos mediante similitud de coseno.
    """
    def __init__(self):
        self.__documentos = {}  # Diccionario privado {id_doc: Documento}

    def __add__(self, otro):
        """Añade un Documento al índice si es una instancia válida."""
        if isinstance(otro, Documento):
            self.__documentos[otro.id_doc] = otro
        return self

    def __len__(self):
        """Número de documentos en el índice."""
        return len(self.__documentos)

    def __contains__(self, id_doc):
        """Comprueba si un id_doc está en el índice."""
        return id_doc in self.__documentos

    @staticmethod
    def similitud(v1, v2):
        """
        Similitud del coseno entre dos diccionarios de frecuencias. 
        Si alguno está vacío, devuelve 0.0.
        Fórmula: coseno = Σ v1[t] * v2[t] / (√Σ v1[t]² * √Σ v2[t]²)
        """
        if not v1 or not v2:
            return 0.0

        # Producto escalar (numerador)
        producto_escalar = sum(v1.get(t, 0) * v2.get(t, 0) for t in set(v1) & set(v2))
        
        if producto_escalar == 0:
            return 0.0

        # Magnitudes (denominador)
        mag1 = math.sqrt(sum(val ** 2 for val in v1.values()))
        mag2 = math.sqrt(sum(val ** 2 for val in v2.values()))

        if mag1 == 0 or mag2 == 0:
            return 0.0

        return producto_escalar / (mag1 * mag2)

    def buscar(self, consulta, k=2, umbral=0.1):
        """
        Convierte la consulta a términos, calcula la similitud con cada documento 
        y devuelve una lista de tuplas (documento, puntuacion) ordenada de mayor a menor,
        con un máximo de k resultados y solo los que superen el umbral (redondeado a 3 decimales).
        """
        # Creamos un Documento temporal para aprovechar el método terminos() y limpiar stopwords/puntuación
        doc_consulta = Documento("QUERY", "Consulta", consulta)
        term_consulta = doc_consulta.terminos()

        resultados = []
        for doc in self.__documentos.values():
            term_doc = doc.terminos()
            score = self.similitud(term_consulta, term_doc)
            score_redondeado = round(score, 3)
            
            if score_redondeado >= umbral:
                resultados.append((doc, score_redondeado))

        # Ordenamos de mayor a menor puntuación
        resultados.sort(key=lambda x: x[1], reverse=True)
        return resultados[:k]


class AsistenteRAG:
    """
    Construye prompts aumentados con contexto recuperado de la base de conocimiento.
    """
    def __init__(self, indice, instrucciones):
        self.indice = indice
        self.instrucciones = instrucciones

    def construir_prompt(self, pregunta, k=2):
        """
        Construye el prompt para el LLM:
        - Si no hay resultados, incluye CONTEXTO: (sin documentos relevantes)
        - Si hay resultados, incluye un bloque [id_doc] texto por documento.
        """
        resultados = self.indice.buscar(pregunta, k=k)
        
        lineas = [f"SISTEMA: {self.instrucciones}"]
        
        if not resultados:
            lineas.append("CONTEXTO: (sin documentos relevantes)")
        else:
            lineas.append("CONTEXTO:")
            for doc, _ in resultados:
                lineas.append(f"[{doc.id_doc}] {doc.texto}")
                
        lineas.append(f"PREGUNTA: {pregunta}")
        return "\n".join(lineas)

    def fuentes(self, pregunta, k=2):
        """Devuelve una lista con los id_doc usados en la búsqueda."""
        resultados = self.indice.buscar(pregunta, k=k)
        return [doc.id_doc for doc, _ in resultados]


# =====================================================================
# CÓDIGO DE PRUEBA PROVISTO
# =====================================================================

indice = IndiceDocumental()
indice + Documento("POL-01", "Teletrabajo", "El teletrabajo se permite dos días por semana previa aprobación del responsable.")
indice + Documento("POL-02", "Vacaciones", "Cada empleado dispone de 23 días laborables de vacaciones al año. Las vacaciones se solicitan en el portal.")
indice + Documento("POL-03", "Gastos de viaje", "Los gastos de viaje se reembolsan con ticket. El límite de dieta es de 45 euros por día.")
indice + Documento("POL-04", "Formación", "La empresa financia certificaciones técnicas hasta 1500 euros al año.")
print(len(indice), "POL-03" in indice, "POL-99" in indice)
print(Documento("X", "", "¿Cuántos días de vacaciones tengo al año?").terminos())

for doc, puntuacion in indice.buscar("¿Cuántos días de vacaciones tengo al año?", k=3):
    print(doc, puntuacion)

asistente = AsistenteRAG(indice, "Responde solo con el contexto. Si no está, di que no lo sabes. Cita las fuentes.")
print(asistente.construir_prompt("¿Cuál es el límite de dieta en un viaje?", k=1))
print(asistente.fuentes("¿Cuántos días de vacaciones tengo al año?"))
print(asistente.construir_prompt("¿Hay parking gratuito?"))
print(IndiceDocumental.similitud({"a": 1}, {}))