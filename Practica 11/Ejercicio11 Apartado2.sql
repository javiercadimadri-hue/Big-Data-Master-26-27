INSERT INTO dbo.Hub_Producto (ProductoID, FechaCarga, RecordSource)
SELECT DISTINCT s.ProductoID, s.FechaCarga, s.RecordSource
FROM dbo.Stage_Ventas AS s
WHERE s.VentaID = 4
  AND NOT EXISTS (
      SELECT 1 FROM dbo.Hub_Producto AS h WHERE h.ProductoID = s.ProductoID
  );