# ══════════════════════════════════════════════════════════════════════════════
# screens/main_screen.py — Dashboard con tema visual por prototipo
# ══════════════════════════════════════════════════════════════════════════════
import flet as ft
from gauge import gauge_color
from permisos import puede, color_proto, color_dark_proto, INFO_PROTO
from theme import (
    AZUL, AZUL_CLARO, FONDO, BLANCO, ROJO, VERDE, VERDE_CLARO,
    TURQUESA, NARANJA, GRIS, GRIS_CLARO, PANEL, PANEL_OSC, PANEL_DECO,
    ICO_WATER, ICO_TODAY, ICO_WEEK, ICO_WARN, ICO_SHIELD,
    ICO_SCIENCE, ICO_PLAY, ICO_RELOAD,
    ico, mk_img, sombra, btn_glow, container_deco, metrica_card, btn_primario,
    bottom_nav_bar,
)


def _bloq(msg):
    """Tarjeta bloqueada sin relleno."""
    return ft.Container(
        content=ft.Row([
            ft.Icon("lock", color="#333", size=15),
            ft.Text(msg, size=10, color="#444", italic=True),
        ], spacing=6),
        bgcolor="#060606", border_radius=10,
        padding=ft.padding.symmetric(horizontal=12, vertical=10),
        border=ft.border.all(1, "#181818"),
    )


def _bloq_upgrade(msg):
    """Tarjeta bloqueada con sugerencia de upgrade."""
    return ft.Container(
        content=ft.Row([
            ft.Container(content=ft.Icon("lock", color="#333", size=18),
                bgcolor="#0d0d0d", border_radius=8, padding=7,
                width=36, height=36, alignment=ft.alignment.center,
                border=ft.border.all(1, "#1a1a1a")),
            ft.Container(width=8),
            ft.Column([
                ft.Text("No disponible en este prototipo",
                    size=11, color="#444", weight=ft.FontWeight.W_600),
                ft.Text(msg, size=10, color="#383838"),
            ], spacing=1, expand=True),
        ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
        bgcolor="#060606", border_radius=12,
        padding=ft.padding.symmetric(horizontal=12, vertical=12),
        border=ft.border.all(1, "#181818"),
    )


def _mini(label, valor, color):
    return ft.Column([
        ft.Text(label, size=9, color=GRIS, text_align=ft.TextAlign.CENTER),
        ft.Text(valor, size=12, color=color, weight=ft.FontWeight.W_700,
            text_align=ft.TextAlign.CENTER),
    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=1)


def pantalla_main(page, e, widgets, on_simular, on_fuga, on_reset, ir, _nav_ir):
    e.get("_actualizar_ui", lambda: None)()

    n_alertas = e["notif_pendientes"]
    proto     = e.get("prototipo", "Nakuy")
    info      = INFO_PROTO.get(proto, {})
    cp        = info.get("color",      AZUL)        # color principal del prototipo
    cd        = info.get("color_dark", "#040f24")   # fondo oscuro del prototipo
    cm        = info.get("color_mid",  "#071530")   # color medio
    emoji     = info.get("emoji",      "💧")
    modo_real = e.get("modo_real", False)

    # ── Header con tema del prototipo ─────────────────────────────────────────
    header = ft.Container(
        content=ft.Row([
            ft.Container(content=mk_img("logo.jpg", 28, 28), width=28, height=28,
                border_radius=ft.border_radius.all(14),
                clip_behavior=ft.ClipBehavior.ANTI_ALIAS),
            ft.Column([
                ft.Row([
                    ft.Text("NakuySystem", size=13, weight=ft.FontWeight.W_900, color=BLANCO),
                    ft.Container(width=6),
                    ft.Container(
                        content=ft.Row([
                            ft.Text(emoji, size=11),
                            ft.Text(proto, size=10, color=cp, weight=ft.FontWeight.W_700),
                        ], spacing=4, tight=True),
                        bgcolor=cp + "22", border_radius=12,
                        padding=ft.padding.symmetric(horizontal=8, vertical=3),
                        border=ft.border.all(1, cp),
                    ),
                ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                ft.Row([
                    ft.Text(f"Hola, {e.get('usuario','')} 👋", size=9, color=GRIS),
                    ft.Container(width=8),
                    ft.Container(
                        content=ft.Text(
                            "🟢 Hardware real" if modo_real else "🟡 Simulación",
                            size=9,
                            color=VERDE if modo_real else NARANJA,
                        ),
                    ),
                ], spacing=0),
            ], spacing=2, expand=True),
            ft.Row([widgets["dot_conn"], widgets["lbl_conn"]], spacing=4),
        ], spacing=8, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        bgcolor=cd,
        padding=ft.padding.symmetric(horizontal=12, vertical=10),
        border=ft.border.only(bottom=ft.BorderSide(2, cp)),
        shadow=ft.BoxShadow(blur_radius=12, color=cp+"44",
            offset=ft.Offset(0,3), spread_radius=1),
    )

    secciones = []

    # ── 1. Gauge tinaco (todos) ───────────────────────────────────────────────
    secciones.append(ft.Container(height=8))
    secciones.append(ft.Container(
        content=ft.Column([
            ft.Row([
                ft.Text("Nivel del tinaco", size=12, color=cp,
                    weight=ft.FontWeight.W_700),
                ft.Container(expand=True),
                widgets["txt_est"],
            ]),
            ft.Container(height=4),
            ft.Row([widgets["gauge_img"]], alignment=ft.MainAxisAlignment.CENTER),
            ft.Container(height=6),
            widgets["barra"],
        ], spacing=0),
        bgcolor=cd, border_radius=16,
        padding=12,
        border=ft.border.all(2, cp),
        shadow=ft.BoxShadow(blur_radius=20, color=cp+"44",
            offset=ft.Offset(0,4), spread_radius=1),
        on_click=lambda _: ir("detalle_nivel"), ink=True,
    ))

    # ── 2. Flujo (todos) ───────────────────────────────────────────────────────
    secciones.append(ft.Container(height=8))
    secciones.append(ft.Container(
        content=ft.Row([
            ft.Container(content=ico(ICO_WATER, cp, 20), bgcolor=cm,
                border_radius=10, padding=7, width=38, height=38,
                alignment=ft.alignment.center),
            ft.Container(expand=True),
            ft.Column([
                ft.Text("Flujo", size=10, color=GRIS),
                widgets["txt_flujo"],
            ], spacing=2),
            ft.Container(width=6),
            ico("chevron_right", GRIS, 14),
        ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
        bgcolor=cd, border_radius=12, padding=12, expand=True,
        border=ft.border.all(1.5, cp+"88"),
        shadow=ft.BoxShadow(blur_radius=8, color=cp+"33",
            offset=ft.Offset(0,2), spread_radius=0),
        on_click=lambda _: ir("detalle_flujo"), ink=True,
    ))

    # ── 3. Consumo (todos) ────────────────────────────────────────────────────
    secciones.append(ft.Container(height=6))
    secciones.append(ft.Row([
        ft.Container(
            content=ft.Column([
                ft.Row([ft.Container(content=ico(ICO_TODAY, VERDE, 18), bgcolor=cm,
                    border_radius=8, padding=6, width=34, height=34,
                    alignment=ft.alignment.center)]),
                ft.Text("Hoy", size=10, color=GRIS),
                widgets["txt_hoy"],
            ], spacing=3),
            bgcolor=cd, border_radius=12, padding=12, expand=True,
            border=ft.border.all(1, VERDE+"66"),
        ),
        ft.Container(width=8),
        ft.Container(
            content=ft.Column([
                ft.Row([ft.Container(content=ico(ICO_WEEK, cp, 18), bgcolor=cm,
                    border_radius=8, padding=6, width=34, height=34,
                    alignment=ft.alignment.center)]),
                ft.Text("Semana", size=10, color=GRIS),
                widgets["txt_semana"],
            ], spacing=3),
            bgcolor=cd, border_radius=12, padding=12, expand=True,
            border=ft.border.all(1, cp+"66"),
        ),
    ]))

    # ── 4. Receptor tiempo real (solo NakuySmart) ──────────────────────────────
    secciones.append(ft.Container(height=8))
    if puede(e, "tiempo_real"):
        secciones.append(ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Container(content=ft.Icon("sensors", color=cp, size=18),
                        bgcolor=cm, border_radius=8, padding=6,
                        border=ft.border.all(1.5, cp)),
                    ft.Container(width=8),
                    ft.Column([
                        ft.Text("Receptor en Tiempo Real", size=12,
                            color=cp, weight=ft.FontWeight.W_700),
                        ft.Text("Señal activa · NakuySmart", size=10, color=GRIS),
                    ], spacing=0, expand=True),
                    ft.Container(
                        content=ft.Container(width=10, height=10,
                            border_radius=5, bgcolor=VERDE),
                        shadow=ft.BoxShadow(blur_radius=8, color="#aa00e676",
                            offset=ft.Offset(0,0), spread_radius=2),
                    ),
                ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
                ft.Container(height=10),
                ft.Row([
                    _mini("📡 Señal",    "ACTIVA",              VERDE),
                    _mini("🔄 Refresco", "3 seg",               cp),
                    _mini("📶 Calidad",  "Alta",                AZUL_CLARO),
                    _mini("💧 Nivel",    f"{e['pct']:.0f}%",
                          gauge_color(e['pct']/100)),
                ], alignment=ft.MainAxisAlignment.SPACE_AROUND),
            ], spacing=0),
            bgcolor=cm, border_radius=16,
            padding=14,
            border=ft.border.all(2, cp),
            shadow=ft.BoxShadow(blur_radius=22, color=cp+"55",
                offset=ft.Offset(0,4), spread_radius=2),
        ))
    else:
        secciones.append(_bloq_upgrade(
            "🧠 NakuySmart incluye receptor en tiempo real"))

    # ── 5b. Monitoreo Predictivo (solo NakuySmart) ───────────────────────────
    if puede(e, "tiempo_real"):
        secciones.append(ft.Container(height=8))
        secciones.append(ft.Container(
            content=ft.Row([
                ft.Container(
                    content=ft.Icon("radar", color="#00e5ff", size=20),
                    bgcolor="#041e24", border_radius=10, padding=8,
                    border=ft.border.all(1.5, "#00e5ff"),
                    shadow=ft.BoxShadow(blur_radius=12, color="#00e5ff55",
                        offset=ft.Offset(0,0), spread_radius=2),
                ),
                ft.Container(width=10),
                ft.Column([
                    ft.Text("Monitoreo Predictivo", size=13,
                        color="#00e5ff", weight=ft.FontWeight.W_900),
                    ft.Text("Análisis de consumo · escaneo periódico",
                        size=10, color=GRIS),
                ], spacing=1, expand=True),
                ft.Icon("arrow_forward_ios", color="#00e5ff", size=14),
            ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
            bgcolor="#031a1f", border_radius=14,
            padding=ft.padding.symmetric(horizontal=14, vertical=14),
            border=ft.border.all(2, "#00e5ff"),
            shadow=ft.BoxShadow(blur_radius=20, color="#00e5ff44",
                offset=ft.Offset(0,3), spread_radius=1),
            on_click=lambda _: ir("predictivo"), ink=True,
        ))

    # ── 5. Electroválvula (NakuyAdvanced y NakuySmart) ────────────────────────
    secciones.append(ft.Container(height=8))
    if puede(e, "cerrar_suministro"):
        secciones.append(ft.Container(
            content=ft.Column([
                ft.Row([
                    ico("settings_remote", cp, 16),
                    ft.Text("Electroválvula", size=12, color=cp,
                        weight=ft.FontWeight.W_700),
                    ft.Container(expand=True),
                    ico("chevron_right", GRIS, 14),
                ], spacing=6),
                ft.Container(height=6),
                ft.Row([widgets["btn_valvula_c"]]),
            ], spacing=0),
            bgcolor=cd, border_radius=14,
            padding=12,
            border=ft.border.all(2, cp),
            shadow=ft.BoxShadow(blur_radius=12, color=cp+"44",
                offset=ft.Offset(0,3), spread_radius=1),
            on_click=lambda _: ir("detalle_valvula"), ink=True,
        ))
    else:
        secciones.append(_bloq_upgrade(
            "⚡ NakuyAdvanced incluye control de válvula"))

    # ── 6. Estado de fugas (solo NakuySmart) ──────────────────────────────────
    secciones.append(ft.Container(height=8))
    if puede(e, "detectar_fugas"):
        if puede(e, "detectar_fugas"):
            chips = []
            if puede(e, "detectar_fugas"):    chips.append(widgets["chip_fuga_c"])
            if puede(e, "cerrar_suministro"): chips.append(widgets["chip_valvula_c"])
            if chips:
                secciones.append(ft.Row(chips, spacing=8))
                secciones.append(ft.Container(height=8))
        ultima_fuga = next((a for a in e["alertas"] if a.get("tipo")=="fuga"), None)
        uf_color  = ROJO  if ultima_fuga else VERDE
        uf_titulo = "⚠ ÚLTIMA FUGA DETECTADA" if ultima_fuga else "✔ SIN FUGAS"
        uf_sub    = ultima_fuga["mensaje"] if ultima_fuga else "El sistema opera correctamente"
        uf_ts     = str(ultima_fuga.get("timestamp",""))[:19].replace("T"," ") if ultima_fuga else ""
        uf_bg     = "#2a0008" if ultima_fuga else "#001a0a"
        uf_borde  = "#ff3d57" if ultima_fuga else "#00e676"
        secciones.append(ft.Container(
            content=ft.Row([
                ft.Container(
                    content=ico(ICO_WARN if ultima_fuga else ICO_SHIELD, uf_color, 24),
                    bgcolor="#ff0a2a" if ultima_fuga else "#00c853",
                    border_radius=12, padding=10, width=48, height=48,
                    alignment=ft.alignment.center,
                    shadow=ft.BoxShadow(blur_radius=16, color="#cc"+uf_borde[1:],
                        offset=ft.Offset(0,0), spread_radius=3)),
                ft.Container(width=10),
                ft.Column([
                    ft.Text(uf_titulo, size=12, color=uf_color, weight=ft.FontWeight.W_900),
                    ft.Text(uf_sub, size=10, color=BLANCO),
                    ft.Text(f"🕐 {uf_ts}", size=9, color=uf_color) if uf_ts else ft.Container(),
                ], spacing=2, expand=True),
                ico("chevron_right", uf_color, 16),
            ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
            bgcolor=uf_bg, border_radius=14,
            padding=ft.padding.symmetric(horizontal=14, vertical=12),
            border=ft.border.all(2, uf_borde),
            shadow=ft.BoxShadow(blur_radius=20 if ultima_fuga else 6,
                color="#aa"+uf_borde[1:], offset=ft.Offset(0,3), spread_radius=1),
            on_click=lambda _: ir("ultima_fuga"), ink=True,
        ))
    else:
        secciones.append(_bloq_upgrade(
            "🧠 NakuySmart detecta fugas automáticamente"))

    # ── 7. Modo Demo ──────────────────────────────────────────────────────────
    secciones.append(ft.Container(height=8))
    demo_btns = [
        ft.Row([
            btn_glow(btn_primario("Simular", ICO_PLAY, FONDO, cp, on_simular), cp),
            btn_glow(btn_primario("Reiniciar", ICO_RELOAD, FONDO, NARANJA, on_reset), NARANJA),
        ], spacing=8),
    ]
    if puede(e, "detectar_fugas"):
        demo_btns += [ft.Container(height=6),
            btn_glow(btn_primario("Simular Fuga", ICO_WARN, FONDO, ROJO, on_fuga), ROJO)]
    else:
        demo_btns += [ft.Container(height=6),
            _bloq("Simular Fuga — disponible en NakuySmart")]

    secciones.append(ft.Container(
        content=ft.Column([
            ft.Row([
                ft.Container(content=ico(ICO_SCIENCE, cp, 16),
                    bgcolor=cm, border_radius=6, padding=5),
                ft.Column([
                    ft.Text("Modo Demo", size=12, color=cp, weight=ft.FontWeight.W_700),
                    ft.Text("Prueba sin hardware físico", size=10, color=GRIS),
                ], spacing=0),
            ], spacing=8),
            ft.Container(height=8),
            *demo_btns,
        ], spacing=0),
        bgcolor=cd, border_radius=14,
        padding=12,
        border=ft.border.all(1.5, cp+"88"),
    ))

    secciones.append(ft.Container(height=12))

    return ft.Column([
        header,
        ft.Container(
            content=ft.Column(secciones, spacing=0, scroll=ft.ScrollMode.AUTO),
            padding=ft.padding.symmetric(horizontal=10),
            expand=True,
        ),
        bottom_nav_bar("main", lambda d: _nav_ir(d), n_alertas),
    ], spacing=0, expand=True)
