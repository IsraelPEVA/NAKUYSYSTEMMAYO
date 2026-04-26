#!/usr/bin/env python3
"""
preparar_db.py — Crea la base de datos MySQL 'nakuy' con todas las tablas.
Esto soluciona el error en tiempo de compilación de sqlx.
Ejecutar:
    python preparar_db.py
"""
import mysql.connector
import sys

# Configuración de conexión (Ajusta según tu entorno si es necesario)
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "mysql"
}
DB_NAME = "nakuy"

sql_commands = [
    """
    CREATE TABLE IF NOT EXISTS dispositivos (
        id INT PRIMARY KEY AUTO_INCREMENT,
        tipo VARCHAR(50) NOT NULL,
        nombre VARCHAR(100),
        capacidad_litros DOUBLE,
        prototipo VARCHAR(50) DEFAULT 'Nakuy'
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS mediciones (
        id INT PRIMARY KEY AUTO_INCREMENT,
        dispositivo_id INT,
        timestamp VARCHAR(50),
        nivel_litros DOUBLE,
        temperatura_c DOUBLE,
        flujo_lpm DOUBLE,
        CONSTRAINT fk_dispositivo_med FOREIGN KEY(dispositivo_id) REFERENCES dispositivos(id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS alertas (
        id INT PRIMARY KEY AUTO_INCREMENT,
        dispositivo_id INT,
        tipo VARCHAR(50),
        mensaje TEXT,
        timestamp VARCHAR(50),
        CONSTRAINT fk_dispositivo_ale FOREIGN KEY(dispositivo_id) REFERENCES dispositivos(id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS config (
        clave VARCHAR(100) PRIMARY KEY,
        valor TEXT
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS usuarios (
        id INT PRIMARY KEY AUTO_INCREMENT,
        nombre VARCHAR(100) NOT NULL,
        email VARCHAR(150) UNIQUE,
        password_hash VARCHAR(255),
        created_at VARCHAR(50)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS predicciones (
        id INT PRIMARY KEY AUTO_INCREMENT,
        dispositivo_id INT NOT NULL DEFAULT 1,
        timestamp VARCHAR(50) NOT NULL,
        dias_agua DOUBLE NOT NULL DEFAULT 0,
        consumo_dia DOUBLE NOT NULL DEFAULT 0,
        nivel_actual DOUBLE NOT NULL DEFAULT 0,
        tendencia VARCHAR(50) NOT NULL DEFAULT 'sin_datos',
        anomalia VARCHAR(255) NOT NULL DEFAULT 'ninguna',
        confianza DOUBLE NOT NULL DEFAULT 0,
        lecturas_usadas INT NOT NULL DEFAULT 0,
        modelo_version VARCHAR(50) NOT NULL DEFAULT 'lineal_v1',
        CONSTRAINT fk_dispositivo_pre FOREIGN KEY(dispositivo_id) REFERENCES dispositivos(id)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS historial_acciones (
        id VARCHAR(100) PRIMARY KEY,
        dispositivo_id INT NOT NULL DEFAULT 1,
        usuario VARCHAR(100) NOT NULL,
        accion VARCHAR(100) NOT NULL,
        icono VARCHAR(50) DEFAULT 'flash',
        timestamp VARCHAR(50) NOT NULL,
        CONSTRAINT fk_dispositivo_his FOREIGN KEY(dispositivo_id) REFERENCES dispositivos(id)
    )
    """,
    "INSERT IGNORE INTO config (clave, valor) VALUES ('valvula_abierta', '0')",
    "INSERT IGNORE INTO dispositivos (id, tipo, nombre, capacidad_litros, prototipo) VALUES (1, 'tinaco', 'Tinaco Principal', 1000, 'Nakuy')"
]

def main():
    try:
        # 1. Crear la base de datos si no existe (y borrar si ya existía para vaciar datos)
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        print(f"[INFO] Vaciando base de datos '{DB_NAME}'...")
        cursor.execute(f"DROP DATABASE IF EXISTS {DB_NAME}")
        cursor.execute(f"CREATE DATABASE {DB_NAME}")
        cursor.close()
        conn.close()
        print(f"[OK] Base de datos '{DB_NAME}' recreada y vacía.")

        # 2. Crear las tablas
        DB_CONFIG["database"] = DB_NAME
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        for command in sql_commands:
            try:
                cursor.execute(command)
                print(f"[OK] Comando ejecutado: {command.strip()[:50]}...")
            except mysql.connector.Error as err:
                print(f"[ERROR] En comando: {err}")
        
        # Asegurar columna prototipo si la tabla ya existía
        try:
            cursor.execute("ALTER TABLE dispositivos ADD COLUMN prototipo VARCHAR(50) DEFAULT 'Nakuy'")
            print("[OK] Columna 'prototipo' asegurada.")
        except:
            pass # Ya existe
            
        conn.commit()
        cursor.close()
        conn.close()
        print(f"\n[INFO] MySQL listo. Ahora puedes compilar el backend de Rust.")

    except mysql.connector.Error as err:
        print(f"❌ Error conectando a MySQL: {err}")
        sys.exit(1)

if __name__ == "__main__":
    main()
