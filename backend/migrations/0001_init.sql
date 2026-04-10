CREATE TABLE IF NOT EXISTS dispositivos (
    id INT PRIMARY KEY AUTO_INCREMENT,
    tipo VARCHAR(50) NOT NULL,
    nombre VARCHAR(100),
    capacidad_litros DOUBLE
);

CREATE TABLE IF NOT EXISTS mediciones (
    id INT PRIMARY KEY AUTO_INCREMENT,
    dispositivo_id INT,
    timestamp VARCHAR(50),
    nivel_litros DOUBLE,
    temperatura_c DOUBLE,
    flujo_lpm DOUBLE,
    CONSTRAINT fk_dispositivo_med FOREIGN KEY(dispositivo_id) REFERENCES dispositivos(id)
);