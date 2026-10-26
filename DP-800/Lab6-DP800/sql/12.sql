 INSERT INTO dbo.OrderHistory (CustomerID, ProductID, OrderDate, Quantity, UnitPrice, Status)
 SELECT TOP 50000
     1,
     p.ProductID,
     DATEADD(DAY, -ABS(CHECKSUM(NEWID())) % 365, GETDATE()),
     ABS(CHECKSUM(NEWID())) % 10 + 1,
     p.ListPrice,
     N'Pending'
 FROM SalesLT.Product AS p
 CROSS JOIN SalesLT.Product AS p2
 ORDER BY NEWID();