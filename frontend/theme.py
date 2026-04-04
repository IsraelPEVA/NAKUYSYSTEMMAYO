# ══════════════════════════════════════════════════════════════════════════════
# theme.py — Paleta de colores, iconos y helpers visuales compartidos
# Importado por todos los archivos de pantalla
# ══════════════════════════════════════════════════════════════════════════════
import flet as ft

# ── Colores ────────────────────────────────────────────────────────────────────
AZUL        = "#1a8cff"
AZUL_OSC    = "#0d47a1"
AZUL_CLARO  = "#29b6f6"
AZUL_SUPER  = "#0a1628"
FONDO       = "#0d0d0d"
BLANCO      = "#e8f4fd"
ROJO        = "#ff3d57"
ROJO_CLARO  = "#1a0a0d"
VERDE       = "#00e676"
VERDE_CLARO = "#0a1a10"
TURQUESA    = "#00e5ff"
NARANJA     = "#ff9800"
NARANJA_C   = "#1a1100"
GRIS        = "#7a8ba0"
GRIS_CLARO  = "#1e2d3d"
GRIS_2      = "#111c28"
PANEL       = "#111c28"
PANEL_OSC   = "#0a1628"
PANEL_DECO  = "#141e2a"
AZUL_MARINO = "#0d2b5e"
AZUL_MARINO_BORDE = "#1a4a9f"

# ── Nombres de iconos Material ─────────────────────────────────────────────────
ICO_HOME    = "home"
ICO_NOTIF   = "notifications"
ICO_HISTORY = "history"
ICO_CONFIG  = "settings"
ICO_WATER   = "water_drop"
ICO_TODAY   = "today"
ICO_WEEK    = "date_range"
ICO_LOCK    = "lock"
ICO_UNLOCK  = "lock_open"
ICO_WARN    = "warning"
ICO_CHECK   = "check_circle"
ICO_PLAY    = "play_arrow"
ICO_RELOAD  = "restart_alt"
ICO_SCIENCE = "science"
ICO_SENSOR  = "sensors"
ICO_MEMORY  = "memory"
ICO_INFO    = "info"
ICO_SOLAR   = "solar_power"
ICO_USER    = "person"
ICO_KEY     = "lock"
ICO_ADD     = "add_circle"
ICO_TANK    = "water"
ICO_BACK    = "arrow_back"
ICO_SHIELD  = "shield"

# ── Helpers visuales ───────────────────────────────────────────────────────────
def ico(name, color=AZUL, size=20):
    """Crea un ícono Material con color y tamaño."""
    return ft.Icon(name=name, color=color, size=size)

def mk_img(src, w, h):
    """Crea una imagen o un contenedor vacío si falla."""
    try:    return ft.Image(src=src, width=w, height=h)
    except: return ft.Container(width=w, height=h, bgcolor=PANEL)

def sombra(color="#3300e5ff"):
    """Sombra suave azul para tarjetas."""
    return ft.BoxShadow(blur_radius=15, color=color, offset=ft.Offset(0, 4), spread_radius=1)

def neon(color, radius=24, spread=4):
    """Efecto glow neón de un color dado."""
    glow_color = color + "99" if len(color) == 7 else color
    return ft.BoxShadow(blur_radius=radius, color=glow_color, offset=ft.Offset(0, 0), spread_radius=spread)

def btn_glow(content_widget, color, radius=14):
    """Envuelve un botón en un Container con glow neón."""
    return ft.Container(content=content_widget, border_radius=radius, shadow=neon(color, 22, 3))

def container_deco(content, bgcolor=PANEL_DECO, border_radius=16,
                   border_color=AZUL_CLARO, border_width=1, padding=14,
                   shadow=True, on_click=None):
    """Tarjeta decorada con borde y sombra."""
    return ft.Container(
        content=content, bgcolor=bgcolor, border_radius=border_radius,
        padding=padding, border=ft.border.all(int(border_width), border_color),
        shadow=sombra() if shadow else None, on_click=on_click, ink=bool(on_click),
    )

def card(content, borde=None, on_click=None, padding=14):
    """Tarjeta simple de panel oscuro."""
    return ft.Container(
        content=content, bgcolor=PANEL, border_radius=16, padding=padding,
        border=ft.border.all(1, borde or GRIS_CLARO), shadow=sombra(),
        on_click=on_click, ink=bool(on_click),
    )

def chip(icon_name, icon_color, label, label_color, bg, border_color):
    """Etiqueta pequeña con ícono y texto."""
    return ft.Container(
        content=ft.Row([ico(icon_name, icon_color, 15),
            ft.Text(label, size=11, color=label_color, weight=ft.FontWeight.W_600)],
            spacing=5, tight=True),
        bgcolor=bg, border_radius=20,
        padding=ft.padding.symmetric(horizontal=10, vertical=5),
        border=ft.border.all(1, border_color),
    )

def btn_primario(label, icon_name, color, bg, handler, expand=True):
    """Botón principal con elevación y glow."""
    _dark_bgs = (PANEL, PANEL_OSC, PANEL_DECO, GRIS_2, "#0d2040", "#0d0d0d")
    text_col = color if bg in _dark_bgs else FONDO
    return ft.ElevatedButton(
        content=ft.Row([ico(icon_name, text_col, 18),
            ft.Text(label, size=14, color=text_col, weight=ft.FontWeight.W_800)],
            spacing=8, tight=True, alignment=ft.MainAxisAlignment.CENTER),
        bgcolor=bg, expand=expand, on_click=handler,
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=14),
            padding=ft.padding.symmetric(horizontal=20, vertical=16),
            elevation=6, shadow_color="#66000000"),
    )

def metrica_card(icon_name, icon_color, bg_ico, label, widget_valor, on_click=None):
    """Tarjeta de métrica pequeña (flujo, consumo, etc.)."""
    return ft.Container(
        content=ft.Column([
            ft.Row([
                ft.Container(content=ico(icon_name, icon_color, 20),
                    bgcolor=bg_ico, border_radius=10, padding=7,
                    width=38, height=38, alignment=ft.alignment.center),
                ft.Container(expand=True),
                ico("chevron_right", GRIS, 14) if on_click else ft.Container(),
            ]),
            ft.Text(label, size=10, color=GRIS), widget_valor,
        ], spacing=4),
        bgcolor=PANEL, border_radius=12, padding=12, expand=True,
        border=ft.border.all(1, GRIS_CLARO), shadow=sombra(),
        on_click=on_click, ink=bool(on_click),
    )

def tile(icon_name, label, valor, color=AZUL):
    """Fila de dato con ícono, etiqueta y valor."""
    return ft.Container(
        content=ft.Row([
            ft.Container(content=ico(icon_name, color, 16),
                bgcolor=PANEL_OSC, border_radius=8, padding=6,
                width=32, height=32, alignment=ft.alignment.center),
            ft.Column([ft.Text(label, size=10, color=GRIS),
                ft.Text(valor, size=12, color=BLANCO, weight=ft.FontWeight.W_600)],
                spacing=1, expand=True),
        ], spacing=8, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        padding=ft.padding.symmetric(vertical=4),
    )

def seccion(titulo, items):
    """Sección con título y lista de tiles."""
    return card(ft.Column([
        ft.Text(titulo, size=12, weight=ft.FontWeight.W_700, color=AZUL),
        ft.Divider(color=GRIS_CLARO, height=12), *items,
    ], spacing=6))

def appbar_widget(titulo, bg=PANEL_OSC, on_back=None, extra=None):
    """Barra superior con logo, título y botón opcional de regreso."""
    left = []
    if on_back:
        left.append(ft.Container(content=ico(ICO_BACK, BLANCO, 20),
            on_click=on_back, padding=4, border_radius=20, ink=True))
    left.append(ft.Container(content=mk_img("logo.jpg", 28, 28),
        width=28, height=28, border_radius=ft.border_radius.all(14),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS))
    return ft.Container(
        content=ft.Row([*left,
            ft.Text(titulo, size=16, weight=ft.FontWeight.W_900, color=BLANCO, expand=True),
            extra or ft.Container()],
            spacing=8, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        bgcolor=bg, border=ft.border.only(bottom=ft.BorderSide(1, AZUL)),
        padding=ft.padding.symmetric(horizontal=12, vertical=10),
    )

def bottom_nav_bar(actual, on_change, alertas_count=0):
    """Barra de navegación inferior con 4 pestañas y badge de alertas."""
    items = [(ICO_HOME,"Inicio","main"),(ICO_NOTIF,"Alertas","alertas"),
             (ICO_HISTORY,"Historial","historial"),(ICO_CONFIG,"Ajustes","ajustes")]
    def make_item(icon, label, dest):
        activo = actual == dest
        badge = (ft.Container(
            content=ft.Text(str(alertas_count), size=8, color=FONDO, weight=ft.FontWeight.W_700),
            bgcolor=ROJO, border_radius=8,
            padding=ft.padding.symmetric(horizontal=4, vertical=1),
        ) if dest == "alertas" and alertas_count > 0 else ft.Container())
        return ft.Container(
            content=ft.Column([
                ft.Stack([ico(icon, AZUL if activo else GRIS, 22),
                    ft.Container(content=badge, right=0, top=0)], width=30, height=26),
                ft.Text(label, size=9, color=AZUL if activo else GRIS,
                    weight=ft.FontWeight.W_700 if activo else ft.FontWeight.W_400),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=2),
            expand=True, padding=ft.padding.symmetric(vertical=6),
            bgcolor="#0d2040" if activo else "transparent",
            border_radius=12, on_click=lambda ev, d=dest: on_change(d), ink=True,
        )
    return ft.Container(
        content=ft.Row([make_item(*i) for i in items],
            alignment=ft.MainAxisAlignment.SPACE_AROUND),
        bgcolor=PANEL_OSC, padding=ft.padding.symmetric(horizontal=6, vertical=4),
        border=ft.border.only(top=ft.BorderSide(1, AZUL)), shadow=sombra(),
    )
