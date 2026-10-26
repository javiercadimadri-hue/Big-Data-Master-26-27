/*
Procedure: usp_GetCustomerOrderSummary
Purpose: Retrieve customer order summary information from AdventureWorksLT.
Author: GitHub Copilot
*/
CREATE OR ALTER PROCEDURE dbo.usp_GetCustomerOrderSummary
	@CustomerID INT = NULL
AS
BEGIN
	SET NOCOUNT ON;

	BEGIN TRY
		SELECT
			c.CustomerID,
			c.FirstName,
			c.LastName,
			COUNT(DISTINCT soh.SalesOrderID) AS TotalNumberOfOrders,
			COALESCE(SUM(sod.LineTotal), 0.00) AS TotalOrderAmount,
			MAX(soh.OrderDate) AS LastOrderDate
		FROM SalesLT.Customer AS c
		LEFT JOIN SalesLT.SalesOrderHeader AS soh
			ON soh.CustomerID = c.CustomerID
		LEFT JOIN SalesLT.SalesOrderDetail AS sod
			ON sod.SalesOrderID = soh.SalesOrderID
		WHERE @CustomerID IS NULL
			OR c.CustomerID = @CustomerID
		GROUP BY
			c.CustomerID,
			c.FirstName,
			c.LastName
		ORDER BY
			c.CustomerID;
	END TRY
	BEGIN CATCH
		DECLARE @ErrorMessage NVARCHAR(4000) = ERROR_MESSAGE();
		DECLARE @ErrorSeverity INT = ERROR_SEVERITY();
		DECLARE @ErrorState INT = ERROR_STATE();

		RAISERROR(@ErrorMessage, @ErrorSeverity, @ErrorState);
	END CATCH
END;
