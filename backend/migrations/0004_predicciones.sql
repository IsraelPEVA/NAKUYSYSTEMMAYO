CREATE TABLE IF NOT EXISTS predicciones (
    id              INT PRIMARY KEY AUTO_INCREMENT,
    dispositivo_id  INT NOT NULL DEFAULT 1,
    timestamp       VARCHAR(50) NOT NULL,
    dias_agua       DOUBLE NOT NULL DEFAULT 0,
    consumo_dia     DOUBLE NOT NULL DEFAULT 0,
    nivel_actual    DOUBLE NOT NULL DEFAULT 0,
    tendencia       VARCHAR(50) NOT NULL DEFAULT 'sin_datos',
    anomalia        VARCHAR(255) NOT NULL DEFAULT 'ninguna',
    confianza       DOUBLE NOT NULL DEFAULT 0,
    lecturas_usadas INT NOT NULL DEFAULT 0,
    modelo_version  VARCHAR(50) NOT NULL DEFAULT 'lineal_v1',
    CONSTRAINT fk_dispositivo_pre FOREIGN KEY (dispositivo_id) REFERENCES dispositivos(id)
);
CREATE INDEX idx_pred_disp ON predicciones(dispositivo_id, timestamp);
