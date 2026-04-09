#!/usr/bin/env python3
"""
preparar_db.py — Crea nakuy.db con todas las tablas ANTES de ejecutar cargo build.
Esto soluciona el error "unable to open database file" de sqlx en tiempo de compilación.
Ejecutar UNA SOLA VEZ antes del primer cargo build:
    python preparar_db.py
"""
import sqlite3, os

DB = "nakuy.db"

sql = """
CREATE TABLE IF NOT EXISTS dispositivos (
    id INTEGER PRIMARY KEY,
    tipo TEXT NOT NULL,
    nombre TEXT,
    capacidad_litros REAL,
    prototipo TEXT DEFAULT 'Nakuy'
);

CREATE TABLE IF NOT EXISTS mediciones (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    dispositivo_id INTEGER,
    timestamp TEXT,
    nivel_litros REAL,
    temperatura_c REAL,
    flujo_lpm REAL,
    FOREIGN KEY(dispositivo_id) REFERENCES dispositivos(id)
);

CREATE TABLE IF NOT EXISTS alertas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    dispositivo_id INTEGER,
    tipo TEXT,
    mensaje TEXT,
    timestamp TEXT,
    FOREIGN KEY(dispositivo_id) REFERENCES dispositivos(id)
);

CREATE TABLE IF NOT EXISTS config (
    clave TEXT PRIMARY KEY,
    valor TEXT
);

CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    email TEXT UNIQUE,
    password_hash TEXT,
    created_at TEXT
);

CREATE TABLE IF NOT EXISTS predicciones (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    dispositivo_id INTEGER NOT NULL DEFAULT 1,
    timestamp TEXT NOT NULL,
    dias_agua REAL NOT NULL DEFAULT 0,
    consumo_dia REAL NOT NULL DEFAULT 0,
    nivel_actual REAL NOT NULL DEFAULT 0,
    tendencia TEXT NOT NULL DEFAULT 'sin_datos',
    anomalia TEXT NOT NULL DEFAULT 'ninguna',
    confianza REAL NOT NULL DEFAULT 0,
    lecturas_usadas INTEGER NOT NULL DEFAULT 0,
    modelo_version TEXT NOT NULL DEFAULT 'lineal_v1',
    FOREIGN KEY(dispositivo_id) REFERENCES dispositivos(id)
);

CREATE TABLE IF NOT EXISTS historial_acciones (
    id TEXT PRIMARY KEY,
    dispositivo_id INTEGER NOT NULL DEFAULT 1,
    usuario TEXT NOT NULL,
    accion TEXT NOT NULL,
    icono TEXT DEFAULT 'flash',
    timestamp TEXT NOT NULL,
    FOREIGN KEY(dispositivo_id) REFERENCES dispositivos(id)
);

INSERT OR IGNORE INTO config (clave, valor) VALUES ('valvula_abierta', '0');
INSERT OR IGNORE INTO dispositivos (id, tipo, nombre, capacidad_litros, prototipo)
    VALUES (1, 'tinaco', 'Tinaco Principal', 1000, 'Nakuy');
"""

con = sqlite3.connect(DB)
con.executescript(sql)
con.commit()
con.close()
print(f"✅ {DB} creada con todas las tablas")
print("   Ahora puedes ejecutar: cargo build --release")
