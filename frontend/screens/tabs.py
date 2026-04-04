# ══════════════════════════════════════════════════════════════════════════════
# screens/tabs.py — Pantallas de las pestañas inferiores
#   - pantalla_alertas   : lista de alertas del tinaco con resumen
#   - pantalla_historial : acciones del usuario con 3 filtros
#   - pantalla_ajustes   : info del dispositivo y opciones de cuenta
# ══════════════════════════════════════════════════════════════════════════════
import flet as ft

from theme import (
    AZUL, AZUL_CLARO, AZUL_OSC, FONDO, BLANCO, ROJO, ROJO_CLARO,
    VERDE, VERDE_CLARO, TURQUESA, NARANJA, NARANJA_C, GRIS, GRIS_CLARO,
    PANEL, PANEL_OSC, PANEL_DECO,
    ICO_NOTIF, ICO_HISTORY, ICO_TANK, ICO_SENSOR, ICO_MEMORY,
    ICO_INFO, ICO_SOLAR, ICO_CHECK,
    ico, mk_img, sombra, btn_glow, container_deco, card, tile, seccion,
    appbar_widget, bottom_nav_bar,
)


# ── Alertas ────────────────────────────────────────────────────────────────────
def pantalla_alertas(page, e, _nav_ir):
    """
    Muestra todas las alertas del tinaco/cisterna (no acciones del usuario).
    Incluye resumen de totales, fugas y acciones.
    Botón de papelera para limpiar todas.
    """
    e["notif_pendientes"] = 0

    lista_alertas = ft.ListView(expand=True, spacing=6, padding=ft.padding.all(10))

    def actualizar():
        lista_alertas.controls.clear()
        if not e["alertas"]:
            lista_alertas.controls.append(ft.Container(
                content=ft.Column([
                    ico(ICO_NOTIF, GRIS_CLARO, 40),
                    ft.Text("Sin alertas", color=GRIS, size=13),
                    ft.Text("Las notificaciones aparecerán aquí", color=GRIS, size=11),
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6),
                alignment=ft.alignment.center, padding=40))
            return
        for a in e["alertas"]:
            tipo  = a.get("tipo", "alerta")
            leida = a.get("leida", False)
            ts    = str(a.get("timestamp", ""))[:19].replace("T", " ")
            titulo_a = a.get("titulo", "Alerta")
            if tipo == "fuga":
                c="#ff1744"; bg="#2a0008"; borde="#ff1744"; emoji="🚨"; bw=2.5
            elif tipo == "info":
                c=VERDE;     bg="#001a0a"; borde=VERDE;     emoji="✅"; bw=2.0
            elif tipo == "accion":
                c=NARANJA;   bg=NARANJA_C; borde=NARANJA;   emoji="🔧"; bw=1.5
            else:
                c=AZUL_CLARO;bg=PANEL_OSC; borde=AZUL_CLARO;emoji="🔔"; bw=1.0
            lista_alertas.controls.append(ft.Container(
                content=ft.Row([
                    ft.Container(content=ft.Text(emoji, size=22), bgcolor=bg,
                        border_radius=10,
                        padding=ft.padding.symmetric(horizontal=8, vertical=8),
                        alignment=ft.alignment.center),
                    ft.Column([
                        ft.Row([
                            ft.Text(titulo_a, size=12, weight=ft.FontWeight.W_900, color=c),
                            ft.Container(content=ft.Text("●", size=10, color=ROJO),
                            ) if not leida else ft.Container(),
                        ], spacing=6),
                        ft.Text(a.get("mensaje", ""), size=11, color=BLANCO, weight=ft.FontWeight.W_500),
                        ft.Text(f"🕐 {ts}", size=10, color=c),
                    ], spacing=2, expand=True),
                ], spacing=10, vertical_alignment=ft.CrossAxisAlignment.START),
                bgcolor=bg if not leida else PANEL, border_radius=12, padding=12,
                border=ft.border.all(bw, borde),
                shadow=ft.BoxShadow(blur_radius=12 if tipo=="fuga" else 4,
                    color="#aa"+borde[1:] if tipo=="fuga" else "#330000",
                    offset=ft.Offset(0, 2), spread_radius=0)))

    actualizar()

    n       = len(e["alertas"])
    fugas   = sum(1 for a in e["alertas"] if a.get("tipo") == "fuga")
    acciones= sum(1 for a in e["alertas"] if a.get("tipo") == "accion")

    resumen = container_deco(
        ft.Row([
            ft.Column([ft.Text(str(n),       size=24, weight=ft.FontWeight.W_900, color=BLANCO),
                       ft.Text("Total",       size=10, color=GRIS)],
                      horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=0),
            ft.Container(width=1, height=40, bgcolor=GRIS_CLARO),
            ft.Column([ft.Text(str(fugas),    size=24, weight=ft.FontWeight.W_900, color=ROJO),
                       ft.Text("Fugas",       size=10, color=GRIS)],
                      horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=0),
            ft.Container(width=1, height=40, bgcolor=GRIS_CLARO),
            ft.Column([ft.Text(str(acciones), size=24, weight=ft.FontWeight.W_900, color=VERDE),
                       ft.Text("Acciones",    size=10, color=GRIS)],
                      horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=0),
        ], alignment=ft.MainAxisAlignment.SPACE_AROUND),
        bgcolor=PANEL_DECO, border_color=GRIS_CLARO, padding=14, shadow=True,
    )

    def on_limpiar(ev):
        e["alertas"].clear(); e["notif_pendientes"] = 0
        actualizar()
        page.update()

    return ft.Column([
        appbar_widget(
            f"🔔 Alertas  {'🚨 '+str(fugas)+' FUGA(S)' if fugas > 0 else '✅ Sin fugas'}",
            bg="#2a0008" if fugas > 0 else "#001a0a",
            extra=ft.IconButton(icon="delete_outline", icon_color=GRIS,
                                on_click=on_limpiar, tooltip="Limpiar todo")),
        ft.Container(content=resumen, padding=ft.padding.symmetric(horizontal=10)),
        ft.Container(height=4),
        ft.Container(content=lista_alertas, expand=True,
                     padding=ft.padding.symmetric(horizontal=8)),
        bottom_nav_bar("alertas", lambda d: _nav_ir(d), 0),
    ], spacing=0, expand=True)


# ── Historial ──────────────────────────────────────────────────────────────────
def pantalla_historial(page, e, _nav_ir):
    """
    Muestra las acciones que realizó el usuario en la app
    (NO mediciones del sensor).
    Tiene 3 chips de filtro: Más reciente, Más antigua, Importancia.
    """
    filtro_actual = ["reciente"]

    ICONOS_TIPO = {
        "sesion":        ("person",           VERDE,   "#001a0a"),
        "valvula":       ("settings_remote",  AZUL,    "#001020"),
        "accion":        ("build",            NARANJA, "#1a1100"),
        "fuga":          ("warning",          ROJO,    "#2a0008"),
        "alerta_tinaco": ("water_drop",       ROJO,    "#2a0008"),
        "info":          ("check_circle",     VERDE,   "#001a0a"),
    }

    lista_acciones = ft.ListView(spacing=6, padding=ft.padding.all(10), expand=True)

    def render_lista():
        lista_acciones.controls.clear()
        acciones = list(e["historial_acciones"])
        if not acciones:
            lista_acciones.controls.append(ft.Container(
                content=ft.Column([
                    ico(ICO_HISTORY, GRIS_CLARO, 44),
                    ft.Text("Sin acciones registradas", color=GRIS, size=13),
                    ft.Text("Las acciones aparecerán aquí", color=GRIS, size=11),
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6),
                alignment=ft.alignment.center, padding=50))
            return
        f = filtro_actual[0]
        if   f == "reciente":    acciones = sorted(acciones, key=lambda x: x["timestamp"], reverse=True)
        elif f == "antigua":     acciones = sorted(acciones, key=lambda x: x["timestamp"])
        elif f == "importancia": acciones = sorted(acciones, key=lambda x: (x.get("prioridad", 9), x["timestamp"]))
        for a in acciones:
            tipo = a.get("tipo", "info")
            icon_name, icon_color, icon_bg = ICONOS_TIPO.get(tipo, ("info", AZUL, PANEL_OSC))
            col = a.get("color", AZUL)
            ts  = a.get("timestamp", "")[:16].replace("T", " ")
            lista_acciones.controls.append(ft.Container(
                content=ft.Row([
                    ft.Container(content=ico(icon_name, icon_color, 20),
                        bgcolor=icon_bg, border_radius=10, padding=8,
                        width=40, height=40, alignment=ft.alignment.center),
                    ft.Column([
                        ft.Text(a.get("titulo", "—"), size=13, weight=ft.FontWeight.W_800, color=col),
                        ft.Text(a.get("detalle", ""), size=11, color=BLANCO),
                        ft.Text(f"🕐 {ts}", size=10, color=GRIS),
                    ], spacing=2, expand=True),
                ], spacing=10, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                bgcolor=icon_bg, border_radius=12, padding=12,
                border=ft.border.all(1, col)))

    render_lista()

    chips_row = ft.Row(spacing=6, scroll=ft.ScrollMode.AUTO)

    def mk_chip_filtro(label, key, icon_n, color_act):
        es = filtro_actual[0] == key
        return ft.Container(
            content=ft.Row([
                ico(icon_n, color_act if es else GRIS, 14),
                ft.Text(label, size=11,
                    color=color_act if es else GRIS,
                    weight=ft.FontWeight.W_700 if es else ft.FontWeight.W_400),
            ], spacing=5, tight=True),
            bgcolor="#0d2040" if es else PANEL,
            border_radius=20,
            padding=ft.padding.symmetric(horizontal=12, vertical=7),
            border=ft.border.all(2 if es else 1, color_act if es else GRIS_CLARO),
            on_click=lambda ev, k=key: cambiar_filtro(k),
            ink=True,
        )

    def rebuild_chips():
        chips_row.controls = [
            mk_chip_filtro("⏱ Más reciente",  "reciente",    "schedule", TURQUESA),
            mk_chip_filtro("🕰 Más antigua",   "antigua",     "history",  AZUL_CLARO),
            mk_chip_filtro("⚠️ Importancia",   "importancia", "warning",  NARANJA),
        ]

    def cambiar_filtro(key):
        filtro_actual[0] = key
        rebuild_chips()
        render_lista()
        try: page.update()
        except: pass

    rebuild_chips()
    total = len(e["historial_acciones"])

    return ft.Column([
        appbar_widget(f"Historial  ({total} acciones)"),
        ft.Container(content=chips_row,
            padding=ft.padding.symmetric(horizontal=10, vertical=8)),
        ft.Divider(color=GRIS_CLARO, height=1),
        ft.Container(content=lista_acciones, expand=True,
            padding=ft.padding.symmetric(horizontal=4)),
        bottom_nav_bar("historial", lambda d: _nav_ir(d), e["notif_pendientes"]),
    ], spacing=0, expand=True)


# ── Ajustes ────────────────────────────────────────────────────────────────────
def pantalla_ajustes(e, ir, _nav_ir):
    """
    Muestra la información del dispositivo, versión y usuario.
    Incluye botón para cambiar de prototipo y cerrar sesión.
    """
    u     = e.get("usuario", "—")
    proto = e.get("prototipo", "Nakuy")

    return ft.Column([
        appbar_widget("Ajustes"),
        ft.Container(content=ft.Column([
            ft.Container(height=8),

            # Perfil
            container_deco(ft.Column([
                ft.Row([ft.Container(content=mk_img("logo.jpg", 60, 60),
                    width=60, height=60,
                    border_radius=ft.border_radius.all(30),
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                    border=ft.border.all(2, AZUL_CLARO),
                    shadow=ft.BoxShadow(blur_radius=20, color="#aa1a8cff",
                                        offset=ft.Offset(0,0), spread_radius=3))],
                    alignment=ft.MainAxisAlignment.CENTER),
                ft.Container(height=6),
                ft.Text("NakuySystem", size=18, weight=ft.FontWeight.W_900,
                    color=TURQUESA, text_align=ft.TextAlign.CENTER),
                ft.Text("✕  BIOPLAS", size=13, weight=ft.FontWeight.W_700,
                    color=BLANCO, text_align=ft.TextAlign.CENTER),
                ft.Text(f"Usuario: {u}", size=11, color=AZUL, weight=ft.FontWeight.W_600),
                ft.Text(f"Prototipo: {proto}", size=11, color=AZUL_CLARO, weight=ft.FontWeight.W_600),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=2),
                bgcolor=PANEL_DECO, border_color=TURQUESA, padding=16, shadow=True),

            ft.Container(height=8),

            seccion("Dispositivo", [
                tile(ICO_TANK,   "Depósito", "Tinaco Bioplas — 1000 L",        AZUL_CLARO),
                tile(ICO_SENSOR, "Sensor",   "Radar 60 GHz HLK-LD6001A",       AZUL),
                tile(ICO_MEMORY, "Micro",    "FPGA Tang Nano 9K · RISC-V",     AZUL_OSC),
            ]),

            ft.Container(height=8),

            seccion("Acerca de", [
                tile(ICO_INFO,  "Versión", "NakuySystem v1.2"),
                tile(ICO_SOLAR, "Energía", "Solar + LiFePO4 · 5 días", NARANJA),
            ]),

            ft.Container(height=8),

            # Botón cambiar prototipo
            btn_glow(ft.ElevatedButton(
                content=ft.Row([
                    ft.Icon("devices", color=AZUL_CLARO, size=16),
                    ft.Text("Cambiar prototipo", size=12, color=AZUL_CLARO,
                        weight=ft.FontWeight.W_700),
                ], spacing=6, tight=True),
                bgcolor=PANEL_OSC, expand=True,
                on_click=lambda _: ir("seleccionar_prototipo"),
                style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10),
                    side=ft.BorderSide(1.5, AZUL_CLARO),
                    padding=ft.padding.symmetric(horizontal=12, vertical=10))),
                AZUL_CLARO),

            ft.Container(height=8),

            # Botón cerrar sesión
            btn_glow(ft.ElevatedButton(
                content=ft.Row([
                    ft.Icon("logout", color=ROJO, size=16),
                    ft.Text("Cerrar sesión", size=12, color=ROJO, weight=ft.FontWeight.W_700),
                ], spacing=6, tight=True),
                bgcolor=ROJO_CLARO, expand=True,
                on_click=lambda _: ir("splash"),
                style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10),
                    side=ft.BorderSide(1, ROJO),
                    padding=ft.padding.symmetric(horizontal=12, vertical=10))),
                ROJO),

            ft.Container(height=16),
        ], spacing=0, scroll=ft.ScrollMode.AUTO),
        padding=ft.padding.symmetric(horizontal=10), expand=True),

        bottom_nav_bar("ajustes", lambda d: _nav_ir(d), e["notif_pendientes"]),
    ], spacing=0, expand=True)
