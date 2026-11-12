class Bebida:
    def ingredientes(self):
        return ["café"]

class ConLeche(Bebida):
    def ingredientes(self):
        return super().ingredientes() + ["leche"]

class ConHielo(Bebida):
    def ingredientes(self):
        return super().ingredientes() + ["hielo"]

class Frappe(ConLeche, ConHielo):
    def ingredientes(self):
        return super().ingredientes() + ["nata"]

class CafeFrio(ConHielo, ConLeche):
    pass

print(Frappe().ingredientes()) # cafe hielo leche nata primero se ponme el padre mas alto y despues de izquierda a derecha
print(CafeFrio().ingredientes())# cafe leche hielo
print([clase.__name__ for clase in Frappe.__mro__]) #Frappe,ConLeche,ConHielo,Bebida

"""
**Preguntas extra:**

1. Dentro de `ConLeche`, `super()` no llama a `Bebida`. ¿A qué clase llama en un objeto `Frappe` y por qué?
2. ¿Por qué `"café"` aparece una sola vez si `ConLeche` y `ConHielo` heredan las dos de `Bebida`?
3. ¿Por qué cambia el orden de los ingredientes en `CafeFrio`?
"""