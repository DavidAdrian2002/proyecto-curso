-- Crear la base de datos
CREATE DATABASE IF NOT EXISTS gestion_empleados;
USE gestion_empleados;

-- Tabla: ZONA
CREATE TABLE zona (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT,
    coordenadas TEXT,
    creado_en DATETIME DEFAULT CURRENT_TIMESTAMP,
    actualizado_en DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Tabla: CUADRILLA
CREATE TABLE cuadrilla (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    zona_id INT,
    creado_en DATETIME DEFAULT CURRENT_TIMESTAMP,
    actualizado_en DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (zona_id) REFERENCES zona(id) ON DELETE SET NULL
);

-- Tabla: COBERTURA
CREATE TABLE cobertura (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE
);

-- Tabla: PUESTO
CREATE TABLE puesto (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE
);

-- Tabla: EMPLEADO
CREATE TABLE empleado (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    dni VARCHAR(20) NOT NULL,
    puesto_id INT,
    cuadrilla_id INT,
    es_jefe BOOLEAN DEFAULT FALSE,
    cobertura_id INT,
    creado_en DATETIME DEFAULT CURRENT_TIMESTAMP,
    actualizado_en DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (puesto_id) REFERENCES puesto(id) ON DELETE SET NULL,
    FOREIGN KEY (cuadrilla_id) REFERENCES cuadrilla(id) ON DELETE SET NULL,
    FOREIGN KEY (cobertura_id) REFERENCES cobertura(id) ON DELETE SET NULL
);

-- Tabla: ACCIDENTE
CREATE TABLE accidente (
    id INT AUTO_INCREMENT PRIMARY KEY,
    empleado_id INT NOT NULL,
    fecha DATE NOT NULL,
    descripcion TEXT,
    tipo_lesion VARCHAR(100),
    estado ENUM('Abierto', 'Cerrado') DEFAULT 'Abierto',
    creado_en DATETIME DEFAULT CURRENT_TIMESTAMP,
    actualizado_en DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (empleado_id) REFERENCES empleado(id) ON DELETE CASCADE
);

-- Tabla: DOCUMENTO DEL EMPLEADO
CREATE TABLE documento_empleado (
    id INT AUTO_INCREMENT PRIMARY KEY,
    empleado_id INT,
    nombre_documento VARCHAR(100),
    url TEXT,
    fecha_subida DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (empleado_id) REFERENCES empleado(id) ON DELETE CASCADE
);
