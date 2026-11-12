# =====================================================================
# EJERCICIO B2 - Pool de conexiones a una base de datos
# =====================================================================
class ConexionBD:
    # --- ATRIBUTOS DE CLASE (Compartidos por todas las conexiones) ---
    MAX_CONEXIONES = 3  # Límite máximo permitido simultáneamente
    abiertas = 0        # Contador global de conexiones actualmente en uso

    def __init__(self, servidor):
        self.servidor = servidor
        self.activa = False  # Cada conexión empieza inactiva por defecto

    def abrir(self):
        # 1. Si la conexión ya estaba abierta previamente
        if self.activa:
            return "ya estaba abierta"
        
        # 2. Si se ha alcanzado o superado el límite máximo permitido en el pool
        if ConexionBD.abiertas >= ConexionBD.MAX_CONEXIONES:
            return "rechazada: límite alcanzado"
        
        # 3. Si todo es correcto, la abrimos y actualizamos el contador global
        self.activa = True
        ConexionBD.abiertas += 1
        return "abierta"

    def cerrar(self):
        # 1. Si la conexión estaba activa, la cerramos y restamos uno al contador global
        if self.activa:
            self.activa = False
            ConexionBD.abiertas -= 1
            return "cerrada"
        
        # 2. Si intentamos cerrar una conexión que ya estaba cerrada
        return "no estaba abierta"

    @classmethod
    def estado_pool(cls):
        # MÉTOD DE CLASE (@classmethod):
        # - NO usa 'self' porque no pertenece a ningún objeto en particular.
        # - Recibe 'cls' (la clase entera) para consultar los atributos globales 
        #   compartidos (cls.abiertas y cls.MAX_CONEXIONES).
        # - Se puede invocar directamente como: ConexionBD.estado_pool()
        return f"{cls.abiertas}/{cls.MAX_CONEXIONES} conexiones en uso"


# =====================================================================
# CÓDIGO DE PRUEBA (Validación oficial del ejercicio)
# =====================================================================
etl_ventas = ConexionBD("pg-prod-01")
etl_stock = ConexionBD("pg-prod-01")
etl_crm = ConexionBD("pg-prod-01")
etl_logs = ConexionBD("pg-prod-01")

print(etl_ventas.abrir(), "|", etl_stock.abrir(), "|", etl_crm.abrir())
print(etl_logs.abrir())
print(etl_ventas.abrir())
print(ConexionBD.estado_pool())
print(etl_stock.cerrar())
print(etl_logs.abrir())
print(etl_stock.cerrar())
print(ConexionBD.estado_pool())