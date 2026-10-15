USE NexarDevPortal;
GO

-- 1. Declaramos una variable para almacenar nuestro vector de prueba
DECLARE @VectorSimulado VECTOR(1536);

-- 2. Simulamos que Copilot ha convertido la frase "Quiero procesar un pago" en un vector.
-- Como no tenemos la API conectada en directo, "robamos" el vector del microservicio de Pagos (ServicioID = 2)
SELECT @VectorSimulado = DescripcionVector 
FROM dbo.Microservicios 
WHERE ServicioID = 2;

-- 3. Ejecutamos tu nuevo motor de búsqueda inteligente
EXEC dbo.BuscarMicroservicioSemantico 
    @VectorPregunta = @VectorSimulado, 
    @TopN = 3;
GO