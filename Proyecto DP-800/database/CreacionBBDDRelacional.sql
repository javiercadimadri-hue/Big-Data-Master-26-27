-- 1. Crear la base de datos para Nexar Payments
CREATE DATABASE NexarDevPortal;
GO

USE NexarDevPortal;
GO

-- 2. Crear las tablas relacionales tradicionales
-- Tabla: Equipos
CREATE TABLE Equipos (
    EquipoID INT IDENTITY(1,1) PRIMARY KEY,
    NombreEquipo VARCHAR(100) NOT NULL,
    TechLead VARCHAR(100) NOT NULL,
    CanalSlack VARCHAR(50) NOT NULL
);

-- Tabla: Microservicios (Relacionada con Equipos)
CREATE TABLE Microservicios (
    ServicioID INT IDENTITY(1,1) PRIMARY KEY,
    EquipoID INT FOREIGN KEY REFERENCES Equipos(EquipoID),
    Nombre VARCHAR(100) NOT NULL,
    Lenguaje VARCHAR(50) NOT NULL,
    Descripcion TEXT NOT NULL,
    Estado VARCHAR(20) NOT NULL
);

-- Tabla: EndpointsAPI (Relacionada con Microservicios)
CREATE TABLE EndpointsAPI (
    EndpointID INT IDENTITY(1,1) PRIMARY KEY,
    ServicioID INT FOREIGN KEY REFERENCES Microservicios(ServicioID),
    Ruta VARCHAR(255) NOT NULL,
    MetodoHTTP VARCHAR(10) NOT NULL,
    DescripcionFuncional TEXT NOT NULL,
    EjemploPayload TEXT NULL
);
GO

-- 3. Poblar las tablas con los datos Legacy (El conocimiento a vectorizar)

-- Insertar Equipos
INSERT INTO Equipos (NombreEquipo, TechLead, CanalSlack) VALUES
('Core Backend', 'Laura Martinez', '#dev-core'),
('Payments Squad', 'Carlos Ruiz', '#dev-payments'),
('Customer Experience', 'Ana Gomez', '#dev-cx');

-- Insertar Microservicios
INSERT INTO Microservicios (EquipoID, Nombre, Lenguaje, Descripcion, Estado) VALUES
(1, 'AuthService', 'C# (.NET 8)', 'Servicio central encargado de la autenticación de usuarios mediante JWT y validación de roles contra Microsoft Entra ID.', 'Activo'),
(2, 'PaymentGateway', 'Go', 'Microservicio de alta concurrencia que procesa transacciones con tarjeta de crédito y se integra con la API de Stripe.', 'Activo'),
(3, 'NotificationWorker', 'Python', 'Proceso en segundo plano que consume colas de RabbitMQ para enviar correos electrónicos y notificaciones push a los usuarios.', 'Activo');

-- Insertar Documentación de Endpoints
INSERT INTO EndpointsAPI (ServicioID, Ruta, MetodoHTTP, DescripcionFuncional, EjemploPayload) VALUES
(1, '/api/v1/auth/login', 'POST', 'Autentica a un usuario usando credenciales de correo y contraseña. Devuelve un token JWT con validez de 1 hora.', '{"email": "user@test.com", "password": "123"}'),
(1, '/api/v1/auth/refresh', 'POST', 'Renueva un token JWT caducado utilizando el refresh token almacenado de forma segura en la cookie HTTP-Only.', NULL),
(2, '/api/v1/payments/charge', 'POST', 'Inicia un cobro en la tarjeta de crédito del usuario. Requiere un token de idempotencia en los headers para evitar cobros duplicados en caso de reintentos.', '{"amount": 50.00, "currency": "EUR", "payment_method_id": "pm_123"}'),
(3, '/api/v1/notifications/send', 'POST', 'Encola un mensaje para ser enviado. Soporta canales como email, SMS y Push. Valida que el formato del correo sea correcto antes de aceptar el request.', '{"userId": 998, "channel": "email", "message": "Tu pedido ha sido enviado"}');
GO