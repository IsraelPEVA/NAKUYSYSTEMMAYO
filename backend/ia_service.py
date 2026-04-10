#!/usr/bin/env python3
# ══════════════════════════════════════════════════════════════════════════════
# ia_service.py — Microservicio IA local para NakuySystem
# Corre en el puerto 8081 junto al backend Rust (puerto 8080)
# No requiere internet — todo es local en el Orange Pi / laptop
# ══════════════════════════════════════════════════════════════════════════════
import mysql.connector
from urllib.parse import urlparse
import os
import logging
from datetime import datetime
from flask import Flask, jsonify

# ── Importar numpy/sklearn con fallback manual ─────────────────────────────────
SKLEARN_OK = False
try:
    import numpy as np                                    # type: ignore
    from sklearn.linear_model import LinearRegression    # type: ignore
    SKLEARN_OK = True
except ImportError:
    pass  # usamos la implementación manual abajo

# ── Configuración (ajustable con variables de entorno) ─────────────────────────
DATABASE_URL = os.environ.get("DATABASE_URL", "mysql://root:mysql@localhost/nakuy")
HOST     = os.environ.get("IA_HOST",        "127.0.0.1")
PORT     = int(os.environ.get("IA_PORT",    "8081"))
MAX_LECT = int(os.environ.get("IA_MAX_LECTURAS", "100"))
MIN_LECT = 3

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [NakuyIA] %(levelname)s: %(message)s",
    datefmt="%H:%M:%S"
)
log = logging.getLogger("nakuy_ia")

app = Flask(__name__)

# ── Utilidad para conectar a MySQL ───────────────────────────────────────────
def get_db_connection():
    result = urlparse(DATABASE_URL)
    username = result.username
    password = result.password
    database = result.path[1:]
    hostname = result.hostname
    port = result.port or 3306
    
    return mysql.connector.connect(
        host=hostname,
        user=username,
        password=password,
        database=database,
        port=port
    )

# ── Regresión lineal manual (cuando sklearn no está) ───────────────────────────
def _regresion_manual(xs, ys):
    n = len(xs)
    if n < 2:
        return 0.0, (ys[0] if ys else 0.0)
    sx  = sum(xs);     sy  = sum(ys)
    sxy = sum(x * y for x, y in zip(xs, ys))
    sx2 = sum(x * x for x in xs)
    d   = n * sx2 - sx ** 2
    if d == 0:
        return 0.0, sy / n
    m = (n * sxy - sx * sy) / d
    b = (sy - m * sx) / n
    return m, b

# ── Lectura de la DB ───────────────────────────────────────────────────────────
def leer_mediciones(dispositivo_id=1, limite=MAX_LECT):
    try:
        con = get_db_connection()
        cur = con.cursor(dictionary=True)
        cur.execute(
            "SELECT nivel_litros, flujo_lpm, temperatura_c, timestamp "
            "FROM mediciones WHERE dispositivo_id = %s "
            "ORDER BY id DESC LIMIT %s",
            (dispositivo_id, limite)
        )
        rows = cur.fetchall()
        cur.close()
        con.close()
        return list(reversed(rows))  # cronológico: antiguo → reciente
    except Exception as ex:
        log.error(f"Error leyendo MySQL: {ex}")
        return []

def guardar_prediccion(datos, dispositivo_id=1):
    try:
        con = get_db_connection()
        cur = con.cursor()
        cur.execute(
            "INSERT INTO predicciones "
            "(dispositivo_id, timestamp, dias_agua, consumo_dia, nivel_actual, "
            "tendencia, anomalia, confianza, lecturas_usadas, modelo_version) "
            "VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
            (
                dispositivo_id,
                datetime.now().isoformat(),
                datos.get("dias_agua", 0),
                datos.get("consumo_dia", 0),
                datos.get("nivel_actual", 0),
                datos.get("tendencia", "sin_datos"),
                datos.get("anomalia", "ninguna"),
                datos.get("confianza", 0),
                datos.get("lecturas_usadas", 0),
                "lineal_v1",
            )
        )
        con.commit()
        cur.close()
        con.close()
    except Exception as ex:
        log.warning(f"No se pudo guardar predicción en MySQL: {ex}")

# ── Motor de predicción ────────────────────────────────────────────────────────
def calcular_prediccion(dispositivo_id=1):
    rows = leer_mediciones(dispositivo_id)

    if len(rows) < MIN_LECT:
        return {
            "error":           "sin_datos_suficientes",
            "detalle":         f"Mínimo {MIN_LECT} lecturas. Actualmente: {len(rows)}.",
            "dias_agua":       0,
            "consumo_dia":     0,
            "nivel_actual":    0,
            "tendencia":       "sin_datos",
            "anomalia":        "ninguna",
            "confianza":       0.0,
            "lecturas_usadas": len(rows),
        }

    niveles = [float(r.get("nivel_litros") or 0) for r in rows]
    flujos  = [float(r.get("flujo_lpm")    or 0) for r in rows]
    n       = len(niveles)
    xs      = list(range(n))

    # Regresión lineal
    if SKLEARN_OK:
        X = np.array(xs).reshape(-1, 1)   # type: ignore[name-defined]
        y = np.array(niveles)              # type: ignore[name-defined]
        modelo = LinearRegression().fit(X, y)   # type: ignore[name-defined]
        pendiente = float(modelo.coef_[0])
    else:
        pendiente, _ = _regresion_manual(xs, niveles)

    # Intervalo entre lecturas (minutos)
    intervalo_min = 5.0
    try:
        t0_str = rows[0].get("timestamp", "")
        t1_str = rows[-1].get("timestamp", "")
        if t0_str and t1_str and n > 1:
            t0 = datetime.fromisoformat(t0_str.replace("Z", "+00:00"))
            t1 = datetime.fromisoformat(t1_str.replace("Z", "+00:00"))
            diff = abs((t1 - t0).total_seconds()) / 60
            if diff > 0:
                intervalo_min = diff / (n - 1)
    except Exception:
        pass

    lecturas_por_dia = (60 / max(intervalo_min, 0.5)) * 24
    consumo_por_lect = max(0.0, -pendiente)
    consumo_dia      = consumo_por_lect * lecturas_por_dia
    nivel_actual     = niveles[-1]
    dias_agua        = (nivel_actual / consumo_dia) if consumo_dia > 0 else 99.0

    delta = niveles[-1] - niveles[0]
    if abs(delta) < 2:         tendencia = "estable"
    elif delta > 5:            tendencia = "llenado"
    elif consumo_dia > 300:    tendencia = "alto"
    elif dias_agua < 1:        tendencia = "critico"
    elif dias_agua < 3:        tendencia = "bajo"
    else:                      tendencia = "normal"

    flujo_max = max(flujos)
    anomalia  = "ninguna"
    if flujo_max > 15 and nivel_actual < 50:
        anomalia = f"Posible fuga — flujo: {flujo_max:.1f} L/min con nivel bajo"
    elif flujo_max > 20:
        anomalia = f"Flujo anormalmente alto: {flujo_max:.1f} L/min"
    elif nivel_actual < 50 and consumo_dia > 0:
        anomalia = f"Nivel crítico: {nivel_actual:.0f} L restantes"

    confianza = min(1.0, n / 50.0)
    if intervalo_min > 60:
        confianza *= 0.7

    resultado = {
        "dias_agua":        round(min(dias_agua, 999.0), 1),
        "consumo_dia":      round(consumo_dia, 1),
        "nivel_actual":     round(nivel_actual, 1),
        "flujo_promedio":   round(sum(flujos) / n, 2),
        "flujo_maximo":     round(flujo_max, 2),
        "tendencia":        tendencia,
        "anomalia":         anomalia,
        "confianza":        round(confianza, 2),
        "lecturas_usadas":  n,
        "intervalo_min":    round(intervalo_min, 1),
        "modelo":           "sklearn_lineal" if SKLEARN_OK else "manual_lineal",
        "timestamp":        datetime.now().isoformat(),
    }

    guardar_prediccion(resultado, dispositivo_id)
    log.info(
        f"Predicción disp.{dispositivo_id}: {dias_agua:.1f} días | "
        f"{consumo_dia:.0f} L/día | {tendencia} | "
        f"confianza: {confianza:.0%}"
    )
    return resultado

# ── Endpoints ──────────────────────────────────────────────────────────────────
@app.route("/prediccion", methods=["GET"])
def ruta_prediccion():
    return jsonify(calcular_prediccion(1))

@app.route("/prediccion/<int:dispositivo_id>", methods=["GET"])
def ruta_prediccion_id(dispositivo_id):
    return jsonify(calcular_prediccion(dispositivo_id))

@app.route("/salud", methods=["GET"])
def ruta_salud():
    db_ok = True
    try:
        con = get_db_connection()
        con.close()
    except Exception as e:
        log.error(f"Error de conexión en salud: {e}")
        db_ok = False
        
    rows  = leer_mediciones(limite=1)
    return jsonify({
        "estado":        "activo",
        "mysql_conectado": db_ok,
        "tiene_datos":   len(rows) > 0,
        "sklearn":       SKLEARN_OK,
        "timestamp":     datetime.now().isoformat(),
    })

# ── Arranque ───────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    lib = "sklearn ✅" if SKLEARN_OK else "sklearn ❌ (usando regresión manual)"
    log.info(f"🧠 NakuySystem IA Service → http://{HOST}:{PORT}")
    log.info(f"   DB         : MySQL (vía DATABASE_URL)")
    log.info(f"   Modelo     : {lib}")
    app.run(host=HOST, port=PORT, debug=False)
