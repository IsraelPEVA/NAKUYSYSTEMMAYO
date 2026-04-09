-- 0005_config_ext.sql — Extensiones para configuración y acciones
-- Añadir prototipo a dispositivos
ALTER TABLE dispositivos ADD COLUMN prototipo TEXT DEFAULT 'Nakuy';

-- Crear tabla de historial de acciones (sincronizada desde la App)
CREATE TABLE IF NOT EXISTS historial_acciones (
    id TEXT PRIMARY KEY, -- ID generado por el cliente (uuid o timestamp)
    dispositivo_id INTEGER NOT NULL DEFAULT 1,
    usuario TEXT NOT NULL,
    accion TEXT NOT NULL,
    icono TEXT DEFAULT 'flash',
    timestamp TEXT NOT NULL,
    FOREIGN KEY(dispositivo_id) REFERENCES dispositivos(id)
);
