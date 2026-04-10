CREATE TABLE IF NOT EXISTS alertas (
    id INT PRIMARY KEY AUTO_INCREMENT,
    dispositivo_id INT,
    tipo VARCHAR(50),
    mensaje TEXT,
    timestamp VARCHAR(50),
    CONSTRAINT fk_dispositivo_ale FOREIGN KEY(dispositivo_id) REFERENCES dispositivos(id)
);

CREATE TABLE IF NOT EXISTS config (
    clave VARCHAR(100) PRIMARY KEY,
    valor TEXT
);

-- Estado inicial de la válvula: cerrada
INSERT IGNORE INTO config (clave, valor) VALUES ('valvula_abierta', '0');
