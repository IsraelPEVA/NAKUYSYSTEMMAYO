# ══════════════════════════════════════════════════════════════════════════════
# main.py — NakuySystem v20 (versión modular)
#
# ESTRUCTURA DEL PROYECTO:
# ┌─────────────────────────────────────────────────┐
# │  main.py          ← ESTE ARCHIVO (orquestador)  │
# │  theme.py         ← Colores, iconos, helpers     │
# │  gauge.py         ← Indicador SVG de nivel       │
# │  screens/
# │    splash.py      ← Pantalla de carga inicial    │
# │    auth.py        ← Bienvenida, login, registro  │
# │    prototipo.py   ← Selección de prototipo       │
# │    main_screen.py ← Dashboard principal          │
# │    detalles.py    ← Nivel, flujo, válvula, fuga  │
# │    tabs.py        ← Alertas, historial, ajustes  │
# │  api/
# │    api_client.py  ← Cliente HTTP al backend Rust │
# └─────────────────────────────────────────────────┘
#
# Para ejecutar:
#   py -3.11 main.py
# ══════════════════════════════════════════════════════════════════════════════
import flet as ft
import threading
import time
import random
import os
import json
from typing import Any

# ── Backend HTTP ───────────────────────────────────────────────────────────────
from api.api_client import (
    get_nivel, abrir_valvula, cerrar_valvula,
    get_alertas, simular_dato, get_historial,
)

# ── Módulos locales ────────────────────────────────────────────────────────────
from theme import (
    AZUL, AZUL_CLARO, FONDO, BLANCO, ROJO, VERDE, VERDE_CLARO,
    TURQUESA, NARANJA, GRIS, GRIS_CLARO, PANEL, PANEL_OSC,
    ICO_LOCK, ICO_UNLOCK,
    ico, sombra, chip, btn_glow,
)
from gauge import generar_gauge, gauge_color
from permisos import puede

from screens.splash      import pantalla_splash
from screens.auth        import pantalla_bienvenida, pantalla_login, pantalla_registro
from screens.prototipo   import pantalla_seleccionar_prototipo
from screens.main_screen import pantalla_main
from screens.detalles    import (
    pantalla_detalle_nivel,
    pantalla_detalle_flujo,
    pantalla_detalle_valvula,
    pantalla_ultima_fuga,
)
from screens.tabs       import pantalla_alertas, pantalla_historial, pantalla_ajustes
from screens.predictivo import pantalla_predictivo

# ── Persistencia de usuarios ───────────────────────────────────────────────────
USERS_FILE = os.path.join(os.path.dirname(__file__), "usuarios.json")

def load_users():
    if os.path.exists(USERS_FILE):
        try:
            with open(USERS_FILE) as f: return json.load(f)
        except: pass
    return {}

def save_users(users):
    with open(USERS_FILE, "w") as f: json.dump(users, f, indent=2)


# ══════════════════════════════════════════════════════════════════════════════
# FUNCIÓN PRINCIPAL
# ══════════════════════════════════════════════════════════════════════════════
def main(page: ft.Page):
    # ── Configuración de la ventana ───────────────────────────────────────────
    page.title   = "NakuySystem"
    # Ícono de la ventana — funciona con .ico en Windows
    try:
        page.window.icon = "logo.ico"
    except Exception:
        pass
    page.bgcolor = FONDO
    page.padding = 0
    page.scroll  = None
    try:    page.theme_mode = ft.ThemeMode.DARK
    except: pass
    try:
        page.window.width = 360;     page.window.height = 640
        page.window.min_width = 320; page.window.min_height = 560
    except:
        try: page.window_width = 360; page.window_height = 640
        except: pass

    users = load_users()

    # ── Estado global de la app ───────────────────────────────────────────────
    # Todo lo que cambia en tiempo real vive aquí.
    e = {
        "nivel": 0.0, "pct": 0.0, "flujo": 0.0,
        "fuga":  False, "valvula": False, "conectado": False,
        "alertas": [], "historial": [],
        "consumo_hoy": 0.0, "consumo_semana": 0.0,
        "ultima_act": "—",
        "usuario": None, "tinacos": [], "tinaco_actual": 0,
        "pantalla": "splash",
        "historial_valvula": [],
        "notif_pendientes": 0,
        "historial_acciones": [],
        "prototipo": "Nakuy",
        "modo_real": False,  # False=simulación, True=hardware real
    }

    # ── Snackbar base ─────────────────────────────────────────────────────────
    snack = ft.SnackBar(content=ft.Text(""), bgcolor=AZUL, duration=3000)
    page.overlay.append(snack)
    _banner_ref: list[Any] = [None]

    def snk(msg, color=AZUL):
        snack.content = ft.Text(msg, color=BLANCO, weight=ft.FontWeight.W_600)
        snack.bgcolor = color; snack.open = True
        try: page.update()
        except: pass

    # ── Notificaciones push ───────────────────────────────────────────────────
    def _ocultar_banner():
        time.sleep(4.5)
        b = _banner_ref[0]
        if b is not None:
            b.opacity = 0.0; b.visible = False
        try: page.update()
        except: pass

    def push_notif(titulo, mensaje, color=ROJO, tipo="alerta"):
        """Agrega una alerta a la lista Y muestra banner flotante 4 seg."""
        ts   = time.strftime("%Y-%m-%dT%H:%M:%S")
        hora = time.strftime("%H:%M:%S")
        e["alertas"].insert(0, {"tipo": tipo, "mensaje": mensaje,
                                "titulo": titulo, "timestamp": ts, "leida": False})
        e["notif_pendientes"] += 1

        if tipo == "fuga":
            emoji="🚨"; det=f"Fuga a las {hora}"; bg="#3a0010"; bc=ROJO;   tc=ROJO
        elif tipo == "info":
            emoji="✅"; det=f"Sin fugas · {hora}"; bg="#003318"; bc=VERDE;  tc=VERDE
        elif tipo == "accion":
            emoji="🔧"; det=mensaje;               bg="#241600"; bc=NARANJA;tc=NARANJA
        else:
            emoji="🔔"; det=mensaje;               bg=PANEL_OSC; bc=AZUL;   tc=AZUL_CLARO

        banner_content = ft.Container(
            content=ft.Row([
                ft.Container(content=ft.Text(emoji, size=24), width=46, height=46,
                    bgcolor=bg, border_radius=12, alignment=ft.alignment.center,
                    border=ft.border.all(2, bc)),
                ft.Column([
                    ft.Row([ft.Text("NakuySystem", size=10, color=GRIS,
                        weight=ft.FontWeight.W_600),
                        ft.Text(f" · {hora}", size=9, color=GRIS)], spacing=0),
                    ft.Text(titulo, size=14, weight=ft.FontWeight.W_900, color=tc),
                    ft.Text(det, size=11, color=BLANCO, max_lines=2,
                        overflow=ft.TextOverflow.ELLIPSIS),
                ], spacing=1, expand=True),
                ft.Container(content=ft.Icon("chevron_right", color=GRIS, size=16),
                    on_click=lambda _: ir("alertas"), padding=4),
            ], spacing=10, vertical_alignment=ft.CrossAxisAlignment.CENTER),
            bgcolor=bg, border_radius=16,
            padding=ft.padding.symmetric(horizontal=14, vertical=10),
            border=ft.border.all(2, bc),
            shadow=ft.BoxShadow(blur_radius=24, color="#aa000000",
                                offset=ft.Offset(0, 6), spread_radius=2),
        )
        b = _banner_ref[0]
        if b is not None:
            b.content = banner_content; b.visible = True; b.opacity = 1.0
            try: page.update()
            except: pass
            threading.Thread(target=_ocultar_banner, daemon=True).start()
        snack.content = ft.Text(f"{emoji} {titulo} — {det}", color=BLANCO,
            weight=ft.FontWeight.W_600)
        snack.bgcolor = bg; snack.duration = 4000; snack.open = True
        try: page.update()
        except: pass

    # ── Registrar acción del usuario ──────────────────────────────────────────
    PRIORIDAD = {"fuga":0,"alerta_tinaco":1,"valvula":2,"accion":3,"sesion":4,"info":5}

    def registrar_accion(tipo, titulo, detalle, color=None):
        ts   = time.strftime("%Y-%m-%dT%H:%M:%S")
        hora = time.strftime("%H:%M:%S")
        e["historial_acciones"].insert(0, {
            "tipo": tipo, "titulo": titulo, "detalle": detalle,
            "timestamp": ts, "hora": hora,
            "color": color or AZUL,
            "prioridad": PRIORIDAD.get(tipo, 9),
        })

    # ── Widgets compartidos (se actualizan en polling) ────────────────────────
    gauge_path = generar_gauge(0, 0)
    widgets = {
        "gauge_img":          ft.Container(width=170, height=170),
        "barra":              ft.ProgressBar(value=0, color=AZUL_CLARO,
                                             bgcolor=GRIS_CLARO, height=10, border_radius=5),
        "txt_est":            ft.Text("Sin datos", size=11, color=GRIS, italic=True),
        "txt_flujo":          ft.Text("—", size=15, weight=ft.FontWeight.W_700, color=AZUL),
        "txt_hoy":            ft.Text("0.0 L", size=15, weight=ft.FontWeight.W_700, color=VERDE),
        "txt_semana":         ft.Text("0.0 L", size=15, weight=ft.FontWeight.W_700, color=AZUL),
        "dot_conn":           ft.Container(width=8, height=8, border_radius=4, bgcolor=ROJO),
        "lbl_conn":           ft.Text("Sin conexión", size=10, color=ROJO),
        "chip_fuga_c":        ft.Container(),
        "chip_valvula_c":     ft.Container(),
        "btn_valvula_c":      ft.Container(),
        "txt_valvula_estado": ft.Text("Cerrada", size=24, weight=ft.FontWeight.W_900, color=GRIS),
        "txt_valvula_presion":ft.Text("Presión: normal", size=12, color=GRIS),
    }

    def refresh_gauge():
        from theme import mk_img as _mk
        widgets["gauge_img"].content = _mk(gauge_path, 170, 170)

    refresh_gauge()

    def rebuild_widgets():
        """Actualiza chips y botón de válvula según estado actual."""
        fuga    = e["fuga"]
        abierta = e["valvula"]
        widgets["chip_fuga_c"].content = chip(
            "warning" if fuga else "check_circle",
            ROJO if fuga else VERDE,
            "¡Fuga!" if fuga else "Sin fugas",
            ROJO if fuga else VERDE,
            "#1a0a0d" if fuga else "#0a1a10",
            ROJO if fuga else VERDE,
        )
        widgets["chip_valvula_c"].content = chip(
            "lock_open" if abierta else "lock",
            TURQUESA if abierta else GRIS,
            "Abierta" if abierta else "Cerrada",
            TURQUESA if abierta else GRIS,
            "#001a1f" if abierta else PANEL,
            TURQUESA if abierta else GRIS_CLARO,
        )
        v_bg = ROJO if abierta else VERDE
        widgets["btn_valvula_c"].content = btn_glow(
            ft.ElevatedButton(
                content=ft.Row([
                    ico(ICO_LOCK if abierta else ICO_UNLOCK, FONDO, 18),
                    ft.Text("Cerrar válvula" if abierta else "Abrir válvula",
                        size=14, weight=ft.FontWeight.W_800, color=FONDO),
                ], spacing=8, tight=True, alignment=ft.MainAxisAlignment.CENTER),
                bgcolor=v_bg, expand=True,
                on_click=lambda ev: on_valvula(ev),
                style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=14),
                    padding=ft.padding.symmetric(horizontal=20, vertical=16), elevation=6),
            ), v_bg,
        )
        widgets["txt_valvula_estado"].value = "Abierta" if abierta else "Cerrada"
        widgets["txt_valvula_estado"].color = TURQUESA if abierta else GRIS

    def actualizar_ui():
        """Actualiza todos los widgets con los datos más recientes."""
        pct = e["pct"] / 100.0
        generar_gauge(pct, e["nivel"])
        refresh_gauge()
        widgets["barra"].value = pct
        widgets["barra"].color = gauge_color(pct)
        if e["nivel"] == 0:
            widgets["txt_est"].value = "Sin datos"; widgets["txt_est"].color = GRIS
        elif pct < 0.2:
            widgets["txt_est"].value = "⚠️ Crítico"; widgets["txt_est"].color = ROJO
        elif pct < 0.5:
            widgets["txt_est"].value = "Nivel bajo"; widgets["txt_est"].color = NARANJA
        else:
            widgets["txt_est"].value = "✓ Normal";   widgets["txt_est"].color = VERDE
        widgets["txt_flujo"].value  = f"{e['flujo']:.1f} lpm"
        widgets["txt_hoy"].value    = f"{e['consumo_hoy']:.1f} L"
        widgets["txt_semana"].value = f"{e['consumo_semana']:.1f} L"
        widgets["dot_conn"].bgcolor = VERDE if e["conectado"] else ROJO
        widgets["lbl_conn"].value   = e["ultima_act"] if e["conectado"] else "Sin conexión"
        widgets["lbl_conn"].color   = VERDE if e["conectado"] else ROJO
        rebuild_widgets()

    e["_actualizar_ui"] = actualizar_ui
    rebuild_widgets()

    # ── Acciones de la válvula ────────────────────────────────────────────────
    def on_valvula(ev):
        r = cerrar_valvula() if e["valvula"] else abrir_valvula()
        if r:
            e["valvula"] = r.get("abierta", False)
            accion = "Abierta" if e["valvula"] else "Cerrada"
            ts = time.strftime("%H:%M:%S")
            e["historial_valvula"].insert(0, {"accion": accion, "hora": ts})
            push_notif("Válvula", f"Válvula {accion.lower()} a las {ts}",
                VERDE if e["valvula"] else NARANJA, "accion")
            registrar_accion("valvula", f"Válvula {accion}",
                f"Acción manual a las {ts}", VERDE if e["valvula"] else NARANJA)
            actualizar_ui()
        else:
            snk("Backend no disponible", ROJO)

    # ── Acciones de modo demo ─────────────────────────────────────────────────
    def on_simular(ev):
        nv = random.uniform(150, 900); fl = random.uniform(0.5, 8)
        r  = simular_dato(nv, fl, 24)
        if r:
            e.update({"nivel": r.get("nivel_litros", nv),
                      "pct":   r.get("porcentaje", 0),
                      "flujo": r.get("flujo_lpm", fl),
                      "fuga":  r.get("fuga_detectada", False),
                      "conectado": True})
            actualizar_ui(); snk(f"Lectura simulada: {nv:.0f} L", AZUL)
        else: snk("Backend no disponible", ROJO)

    def on_fuga(ev):
        r = simular_dato(nivel=30.0, flujo=18.0, temperatura=25.0)
        if r:
            hora = time.strftime("%H:%M:%S")
            e.update({"fuga": True, "nivel": 30.0, "flujo": 18.0,
                      "pct": 3.0, "conectado": True})
            push_notif("Fuga detectada", f"Fuga simulada a las {hora}", ROJO, "fuga")
            actualizar_ui()
        else: snk("Backend no disponible", ROJO)

    def on_reset(ev):
        e.update({"consumo_hoy": 0.0, "consumo_semana": 0.0})
        push_notif("Consumo", "Conteo de consumo reiniciado", VERDE, "accion")
        actualizar_ui()

    # ── Polling: actualiza datos cada 3 segundos ──────────────────────────────
    def polling():
        nv_ant = None
        while True:
            try:
                d = get_nivel()
                if d:
                    e["conectado"] = True
                    nv = float(d.get("nivel_litros") or 0)
                    e["nivel"] = nv;   e["pct"]   = float(d.get("porcentaje") or 0)
                    e["flujo"] = float(d.get("flujo_lpm") or 0)
                    fuga_nueva = bool(d.get("fuga_detectada", False))
                    if fuga_nueva and not e["fuga"] and puede(e, "alertas_fuga"):
                        hora = time.strftime("%H:%M:%S")
                        push_notif("Fuga detectada",
                                   f"Se detectó una fuga a las {hora}", ROJO, "fuga")
                    e["fuga"] = fuga_nueva if puede(e, "detectar_fugas") else False
                    if nv_ant is not None and nv < nv_ant:
                        diff = nv_ant - nv
                        e["consumo_hoy"] += diff; e["consumo_semana"] += diff
                    nv_ant = nv
                    ts = str(d.get("timestamp", ""))[:19].replace("T", " ")
                    e["ultima_act"] = f"Act. {ts}"
                al = get_alertas()
                if al is not None: e["alertas"] = (al + e["alertas"])[:50]
                hi = get_historial(1)
                if hi is not None: e["historial"] = hi
            except: e["conectado"] = False
            try:
                p = e["pantalla"]
                if p in ("main", "detalle_nivel", "detalle_flujo"):
                    actualizar_ui()
                page.update()
            except: pass
            time.sleep(3)

    # ── Navegación entre pantallas ────────────────────────────────────────────
    root = ft.Container(expand=True)

    def ir(pantalla, **kwargs):
        """Cambia la pantalla activa reconstruyendo root.content."""
        e["pantalla"] = pantalla
        e.update(kwargs)

        # Mapa de pantalla → función constructora
        mapa = {
            "splash":               lambda: pantalla_splash(page, e, ir),
            "bienvenida":           lambda: pantalla_bienvenida(ir),
            "login":                lambda: pantalla_login(page, users, e, registrar_accion, ir),
            "registro":             lambda: pantalla_registro(page, users, e, save_users,
                                                               push_notif, registrar_accion, ir),
            "seleccionar_prototipo":lambda: pantalla_seleccionar_prototipo(page, e, registrar_accion, ir),
            "main":                 lambda: pantalla_main(page, e, widgets,
                                                          on_simular, on_fuga, on_reset, ir, _nav_ir),
            "detalle_nivel":        lambda: pantalla_detalle_nivel(e, widgets, ir),
            "detalle_flujo":        lambda: pantalla_detalle_flujo(e, ir),
            "detalle_valvula":      lambda: pantalla_detalle_valvula(page, e, widgets,
                                                                      on_valvula, push_notif,
                                                                      registrar_accion, ir),
            "ultima_fuga":          lambda: pantalla_ultima_fuga(e, ir),
            "alertas":              lambda: pantalla_alertas(page, e, _nav_ir),
            "historial":            lambda: pantalla_historial(page, e, _nav_ir),
            "ajustes":              lambda: pantalla_ajustes(e, ir, _nav_ir),
            "predictivo":           lambda: pantalla_predictivo(page, e, registrar_accion, ir),
        }
        root.content = mapa[pantalla]()
        page.update()

    def _nav_ir(dest):
        """Navega desde la barra inferior limpiando el badge de alertas."""
        e["notif_pendientes"] = 0
        ir(dest)

    # ── Banner push flotante ──────────────────────────────────────────────────
    banner_push = ft.Container(
        visible=False, opacity=0.0,
        top=8, left=8, right=8,
        padding=ft.padding.symmetric(horizontal=12, vertical=8),
        animate_opacity=ft.animation.Animation(300, ft.AnimationCurve.EASE_OUT),
    )
    _banner_ref[0] = banner_push

    # ── Arranque ──────────────────────────────────────────────────────────────
    page.add(ft.Stack([
        ft.Column([root], expand=True, spacing=0),
        banner_push,   # se superpone sobre todo el contenido
    ], expand=True))

    ir("splash")  # pantalla inicial
    threading.Thread(target=polling, daemon=True).start()


if __name__ == "__main__":
    ft.app(target=main, assets_dir="assets")
