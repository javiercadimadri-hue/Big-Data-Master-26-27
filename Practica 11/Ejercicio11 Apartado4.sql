INSERT INTO dbo.Sat_Producto (HubProductoKey, FechaCarga, ProductoNombre, RecordSource)
SELECT h.HubProductoKey, s.FechaCarga, s.ProductoNombre, s.RecordSource
FROM dbo.Stage_Ventas AS s
JOIN dbo.Hub_Producto AS h ON s.ProductoID = h.ProductoID
WHERE s.VentaID = 4
  AND NOT EXISTS (
      SELECT 1 FROM dbo.Sat_Producto AS sp 
      WHERE sp.HubProductoKey = h.HubProductoKey AND sp.FechaCarga = s.FechaCarga
  );