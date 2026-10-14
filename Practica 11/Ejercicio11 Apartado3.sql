INSERT INTO dbo.Sat_Cliente (HubClienteKey, FechaCarga, ClienteNombre, RecordSource)
SELECT h.HubClienteKey, s.FechaCarga, s.ClienteNombre, s.RecordSource
FROM dbo.Stage_Ventas AS s
JOIN dbo.Hub_Cliente AS h ON s.ClienteID = h.ClienteID
WHERE s.VentaID = 4
  AND NOT EXISTS (
      SELECT 1 FROM dbo.Sat_Cliente AS sc 
      WHERE sc.HubClienteKey = h.HubClienteKey AND sc.FechaCarga = s.FechaCarga
  );