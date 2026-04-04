# api/api_client.py — Cliente HTTP hacia el backend Rust (puerto 8080)
#
# Para demo en laptop:   BASE_URL = "http://127.0.0.1:8080/api"
# Con Orange Pi en WiFi: BASE_URL = "http://192.168.1.XX:8080/api"
#   (cambia XX por la IP real del Orange Pi)

import requests

BASE_URL = "http://192.168.1.254:8080/api"
TIMEOUT  = 5

def _get(path):
    try:
        r = requests.get(f"{BASE_URL}{path}", timeout=TIMEOUT)
        return r.json() if r.status_code == 200 else None
    except Exception:
        return None

def _post(path, data=None):
    try:
        r = requests.post(f"{BASE_URL}{path}", json=data or {}, timeout=TIMEOUT)
        return r.json() if r.status_code == 200 else None
    except Exception:
        return None

# ── Endpoints existentes ───────────────────────────────────────────────────────
def get_nivel():                    return _get("/nivel")
def get_historial(id=1):            return _get(f"/mediciones/{id}")
def get_estado_valvula():           return _get("/valvula")
def toggle_valvula():               return _post("/valvula/toggle")
def abrir_valvula():                return _post("/valvula/abrir")
def cerrar_valvula():               return _post("/valvula/cerrar")
def get_alertas():                  return _get("/alertas")

def simular_dato(nivel=750.0, flujo=2.5, temperatura=24.0):
    return _post("/simular", {
        "nivel": nivel, "flujo": flujo, "temperatura": temperatura,
    })

def enviar_dato_sensor(nivel, temperatura, flujo, dispositivo_id=1):
    return _post("/dispositivo", {
        "nivel": nivel, "temperatura": temperatura,
        "flujo": flujo, "dispositivo_id": dispositivo_id,
    })

# ── Endpoint IA ────────────────────────────────────────────────────────────────
def get_prediccion(dispositivo_id: int = 1):
    """
    Solicita predicción al modelo IA local (Rust → Python IA → SQLite).
    Devuelve dict con: dias_agua, consumo_dia, nivel_actual, tendencia,
    anomalia, confianza, lecturas_usadas.
    Devuelve None si el backend no responde.
    """
    return _get(f"/prediccion/{dispositivo_id}")
