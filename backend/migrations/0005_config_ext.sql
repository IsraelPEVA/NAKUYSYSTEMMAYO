-- 0005_config_ext.sql — Extensiones para configuración y acciones
-- Añadir prototipo a dispositivos
ALTER TABLE dispositivos ADD COLUMN prototipo VARCHAR(50) DEFAULT 'Nakuy';

-- Crear tabla de historial de acciones (sincronizada desde la App)
CREATE TABLE IF NOT EXISTS historial_acciones (
    id VARCHAR(100) PRIMARY KEY, -- ID generado por el cliente (uuid o timestamp)
    dispositivo_id INT NOT NULL DEFAULT 1,
    usuario VARCHAR(100) NOT NULL,
    accion VARCHAR(100) NOT NULL,
    icono VARCHAR(50) DEFAULT 'flash',
    timestamp VARCHAR(50) NOT NULL,
    CONSTRAINT fk_dispositivo_his FOREIGN KEY(dispositivo_id) REFERENCES dispositivos(id)
);
