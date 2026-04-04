CREATE TABLE IF NOT EXISTS predicciones (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    dispositivo_id  INTEGER NOT NULL DEFAULT 1,
    timestamp       TEXT    NOT NULL,
    dias_agua       REAL    NOT NULL DEFAULT 0,
    consumo_dia     REAL    NOT NULL DEFAULT 0,
    nivel_actual    REAL    NOT NULL DEFAULT 0,
    tendencia       TEXT    NOT NULL DEFAULT 'sin_datos',
    anomalia        TEXT    NOT NULL DEFAULT 'ninguna',
    confianza       REAL    NOT NULL DEFAULT 0,
    lecturas_usadas INTEGER NOT NULL DEFAULT 0,
    modelo_version  TEXT    NOT NULL DEFAULT 'lineal_v1',
    FOREIGN KEY (dispositivo_id) REFERENCES dispositivos(id)
);
CREATE INDEX IF NOT EXISTS idx_pred_disp ON predicciones(dispositivo_id, timestamp);
