USE NexarDevPortal;
GO

-- 1. Crear roles de base de datos
CREATE ROLE AdminDevPortal;
CREATE ROLE DeveloperUser;
GO

-- 2. Asignar permisos al rol de Administrador (lectura y escritura)
GRANT SELECT, INSERT, UPDATE, DELETE ON Equipos TO AdminDevPortal;
GRANT SELECT, INSERT, UPDATE, DELETE ON Microservicios TO AdminDevPortal;
GRANT SELECT, INSERT, UPDATE, DELETE ON EndpointsAPI TO AdminDevPortal;
GO

-- 3. Asignar permisos al rol de Desarrollador (solo lectura)
GRANT SELECT ON Equipos TO DeveloperUser;
GRANT SELECT ON Microservicios TO DeveloperUser;
GRANT SELECT ON EndpointsAPI TO DeveloperUser;
GO

-- (Opcional) Denegar explícitamente el borrado a los desarrolladores
DENY DELETE ON Microservicios TO DeveloperUser;
GO