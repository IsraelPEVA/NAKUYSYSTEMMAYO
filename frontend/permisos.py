# ══════════════════════════════════════════════════════════════════════════════
# permisos.py — Permisos por prototipo (v21 — intercambio NakuySmart/Advanced)
#
#  Nakuy          → Solo mide nivel y flujo, envía señal básica
#  NakuyAdvanced  → + Válvula (cierra suministro), SIN detección de fugas
#  NakuySmart     → + Fugas + receptor tiempo real (todas las funciones)

# ══════════════════════════════════════════════════════════════════════════════

PERMISOS: dict[str, dict[str, bool]] = {
    "Nakuy": {
        "medir_nivel":       True,
        "medir_flujo":       True,
        "enviar_señal":      True,
        "ver_historial":     True,
        "modo_demo":         True,
        "detectar_fugas":    False,
        "cerrar_suministro": False,
        "tiempo_real":       False,
        "alertas_fuga":      False,
    },
    "NakuyAdvanced": {
        "medir_nivel":       True,
        "medir_flujo":       True,
        "enviar_señal":      True,
        "ver_historial":     True,
        "modo_demo":         True,
        "detectar_fugas":    False,   # NO detecta fugas
        "cerrar_suministro": True,    # SÍ controla válvula
        "tiempo_real":       False,
        "alertas_fuga":      False,
    },
    "NakuySmart": {
        "medir_nivel":       True,
        "medir_flujo":       True,
        "enviar_señal":      True,
        "ver_historial":     True,
        "modo_demo":         True,
        "detectar_fugas":    True,    # SÍ detecta fugas
        "cerrar_suministro": True,    # SÍ controla válvula
        "tiempo_real":       True,    # SÍ receptor tiempo real
        "alertas_fuga":      True,
    },
}

INFO_PROTO: dict[str, dict] = {
    "Nakuy": {
        "color":      "#29b6f6",
        "color_dark": "#041824",
        "color_mid":  "#051e2e",
        "emoji":      "💧",
        "nivel":      "Básico",
        "desc":       "Mide nivel y flujo, envía señal básica",
        "features": [
            ("✅", "Medición de nivel del tinaco"),
            ("✅", "Medición de flujo de agua"),
            ("✅", "Envío de señal al sistema"),
            ("❌", "Control de válvula / suministro"),
            ("❌", "Detección de fugas"),
            ("❌", "Receptor en tiempo real"),
        ],
    },
    "NakuyAdvanced": {
        "color":      "#1a6fd4",
        "color_dark": "#040f24",
        "color_mid":  "#071530",
        "emoji":      "⚡",
        "nivel":      "Avanzado",
        "desc":       "Control de válvula y suministro de agua",
        "features": [
            ("✅", "Medición de nivel del tinaco"),
            ("✅", "Medición de flujo de agua"),
            ("✅", "Envío de señal al sistema"),
            ("✅", "Control de válvula / suministro"),
            ("❌", "Detección de fugas"),
            ("❌", "Receptor en tiempo real"),
        ],
    },
    "NakuySmart": {
        "color":      "#00e5ff",
        "color_dark": "#031a1f",
        "color_mid":  "#041e24",
        "emoji":      "🧠",
        "nivel":      "Smart",
        "desc":       "Sistema completo con tiempo real y detección de fugas",
        "features": [
            ("✅", "Medición de nivel del tinaco"),
            ("✅", "Medición de flujo de agua"),
            ("✅", "Envío de señal al sistema"),
            ("✅", "Control de válvula / suministro"),
            ("✅", "Detección automática de fugas"),
            ("✅", "Receptor en tiempo real"),
        ],
    },
}

def puede(e: dict, funcion: str) -> bool:
    proto = e.get("prototipo", "Nakuy")
    return PERMISOS.get(proto, {}).get(funcion, False)

def color_proto(e: dict) -> str:
    proto = e.get("prototipo", "Nakuy")
    return INFO_PROTO.get(proto, {}).get("color", "#1a8cff")

def color_dark_proto(e: dict) -> str:
    proto = e.get("prototipo", "Nakuy")
    return INFO_PROTO.get(proto, {}).get("color_dark", "#040f24")
