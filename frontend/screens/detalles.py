# ══════════════════════════════════════════════════════════════════════════════
# screens/detalles.py — Pantallas de detalle de cada sensor/actuador
#   - pantalla_detalle_nivel   : gauge grande + estadísticas
#   - pantalla_detalle_flujo   : flujo actual + barra + análisis
#   - pantalla_detalle_valvula : estado + botones abrir/cerrar + historial
#   - pantalla_ultima_fuga     : última fuga o confirmación sin fugas
# ══════════════════════════════════════════════════════════════════════════════
import flet as ft

from gauge import gauge_color
from theme import (
    AZUL, AZUL_CLARO, FONDO, BLANCO, ROJO, ROJO_CLARO, VERDE, VERDE_CLARO,
    TURQUESA, NARANJA, GRIS, GRIS_CLARO, GRIS_2, PANEL, PANEL_OSC, PANEL_DECO,
    ICO_WATER, ICO_TODAY, ICO_WEEK, ICO_WARN, ICO_CHECK, ICO_SHIELD,
    ICO_LOCK, ICO_UNLOCK, ICO_SENSOR,
    ico, sombra, btn_glow, container_deco, card, tile,
    appbar_widget,
)


# ── Detalle Nivel ──────────────────────────────────────────────────────────────
def pantalla_detalle_nivel(e, widgets, ir):
    """
    Muestra el gauge ampliado con porcentaje, litros y capacidad.
    También muestra consumo del día y de la semana.
    """
    pct = e["pct"] / 100.0
    c   = gauge_color(pct)
    return ft.Column([
        appbar_widget("Nivel del Tinaco", on_back=lambda _: ir("main")),
        ft.Container(content=ft.Column([
            ft.Container(height=8),
            container_deco(ft.Column([
                ft.Row([widgets["gauge_img"]], alignment=ft.MainAxisAlignment.CENTER),
                ft.Container(height=8),
                widgets["barra"],
                ft.Container(height=6),
                ft.Row([
                    ft.Column([ft.Text("Nivel", size=10, color=GRIS),
                        ft.Text(f"{e['nivel']:.0f} L", size=18, weight=ft.FontWeight.W_900, color=c)], spacing=1),
                    ft.Column([ft.Text("%", size=10, color=GRIS),
                        ft.Text(f"{e['pct']:.0f}%", size=18, weight=ft.FontWeight.W_900, color=c)], spacing=1),
                    ft.Column([ft.Text("Cap", size=10, color=GRIS),
                        ft.Text("1000 L", size=18, weight=ft.FontWeight.W_900, color=GRIS)], spacing=1),
                ], alignment=ft.MainAxisAlignment.SPACE_AROUND),
            ], spacing=0), bgcolor=PANEL_DECO, border_color=c, padding=14, shadow=True),
            ft.Container(height=8),
            container_deco(ft.Column([
                ft.Text("Estado", size=12, color=AZUL, weight=ft.FontWeight.W_700),
                ft.Divider(color=GRIS_CLARO, height=12),
                tile(ICO_WATER, "Nivel",           f"{e['nivel']:.0f} L de 1000 L",       c),
                tile(ICO_TODAY, "Consumo hoy",     f"{e['consumo_hoy']:.1f} L",            VERDE),
                tile(ICO_WEEK,  "Consumo semana",  f"{e['consumo_semana']:.1f} L",         AZUL),
            ], spacing=2), bgcolor=PANEL_DECO, border_color=GRIS_CLARO, padding=12, shadow=True),
            ft.Container(height=20),
        ], spacing=0, scroll=ft.ScrollMode.AUTO),
        padding=ft.padding.symmetric(horizontal=10), expand=True),
    ], spacing=0, expand=True)


# ── Detalle Flujo ──────────────────────────────────────────────────────────────
def pantalla_detalle_flujo(e, ir):
    """
    Muestra el flujo actual en L/min con barra de referencia.
    Verde = normal, naranja = alto, rojo = muy alto o fuga.
    """
    fl = e["flujo"]
    fc = ROJO if fl > 10 else (NARANJA if fl > 5 else VERDE)
    return ft.Column([
        appbar_widget("Flujo de Agua", on_back=lambda _: ir("main")),
        ft.Container(content=ft.Column([
            ft.Container(height=8),
            container_deco(ft.Column([
                ft.Row([
                    ft.Container(content=ico(ICO_WATER, fc, 32), bgcolor="#001a2e",
                        border_radius=14, padding=12, width=60, height=60,
                        alignment=ft.alignment.center),
                    ft.Column([
                        ft.Text("Flujo actual", size=11, color=GRIS),
                        ft.Text(f"{fl:.2f} L/min", size=26, weight=ft.FontWeight.W_900, color=fc),
                        ft.Text("Litros por minuto", size=10, color=GRIS),
                    ], spacing=1, expand=True),
                ], spacing=12, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                ft.Container(height=12),
                ft.ProgressBar(value=min(fl / 20.0, 1.0), color=fc,
                    bgcolor=GRIS_CLARO, height=12, border_radius=6),
            ], spacing=0), bgcolor=PANEL_DECO, border_color=fc, padding=14, shadow=True),
            ft.Container(height=8),
            container_deco(ft.Column([
                ft.Text("Análisis", size=12, color=AZUL, weight=ft.FontWeight.W_700),
                ft.Divider(color=GRIS_CLARO, height=12),
                tile(ICO_WATER, "Flujo",       f"{fl:.2f} lpm",                              fc),
                tile(ICO_TODAY, "Consumo hoy", f"{e['consumo_hoy']:.1f} L",                  VERDE),
                tile(ICO_WARN,  "Fuga",        "¡DETECTADA!" if e["fuga"] else "Sin anomalías",
                     ROJO if e["fuga"] else VERDE),
            ], spacing=2), bgcolor=PANEL_DECO, border_color=GRIS_CLARO, padding=12, shadow=True),
            ft.Container(height=20),
        ], spacing=0, scroll=ft.ScrollMode.AUTO),
        padding=ft.padding.symmetric(horizontal=10), expand=True),
    ], spacing=0, expand=True)


# ── Detalle Válvula ────────────────────────────────────────────────────────────
def pantalla_detalle_valvula(page, e, widgets, on_valvula,
                              push_notif, registrar_accion, ir):
    """
    Muestra el estado actual de la electroválvula.
    Botones Abrir/Cerrar con confirmación visual.
    Historial de las últimas operaciones.
    """
    abierta = e["valvula"]
    vc      = TURQUESA if abierta else GRIS
    hist    = e["historial_valvula"]

    lista_hist_valvula = ft.ListView(spacing=4, height=140, padding=ft.padding.all(6))

    def rebuild_hist():
        lista_hist_valvula.controls.clear()
        if not hist:
            lista_hist_valvula.controls.append(
                ft.Text("Sin actividad", color=GRIS, size=11))
        else:
            for h in hist[:6]:
                a = h["accion"]
                lista_hist_valvula.controls.append(ft.Container(
                    content=ft.Row([
                        ft.Container(content=ico(ICO_UNLOCK if a=="Abierta" else ICO_LOCK,
                            TURQUESA if a=="Abierta" else GRIS, 14),
                            bgcolor=PANEL_OSC, border_radius=6,
                            padding=4, width=26, height=26, alignment=ft.alignment.center),
                        ft.Text(a, size=12, color=BLANCO, weight=ft.FontWeight.W_600, expand=True),
                        ft.Text(h["hora"], size=10, color=GRIS),
                    ], spacing=8, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                    bgcolor=GRIS_2, border_radius=6,
                    padding=ft.padding.symmetric(horizontal=10, vertical=6)))

    rebuild_hist()

    def on_v_local(ev):
        on_valvula(ev)
        rebuild_hist()
        widgets["txt_valvula_estado"].value  = "Abierta" if e["valvula"] else "Cerrada"
        widgets["txt_valvula_estado"].color  = TURQUESA if e["valvula"] else GRIS
        widgets["txt_valvula_presion"].value = "Flujo activo" if e["valvula"] else "En reposo"
        page.update()

    return ft.Column([
        appbar_widget("Electroválvula", on_back=lambda _: ir("main")),
        ft.Container(content=ft.Column([
            ft.Container(height=8),
            container_deco(ft.Column([
                ft.Row([
                    ft.Container(content=ico(ICO_UNLOCK if abierta else ICO_LOCK, vc, 36),
                        bgcolor="#001a1f" if abierta else GRIS_CLARO,
                        border_radius=18, padding=14, width=72, height=72,
                        alignment=ft.alignment.center),
                    ft.Column([
                        ft.Text("Estado", size=11, color=GRIS),
                        widgets["txt_valvula_estado"],
                        widgets["txt_valvula_presion"],
                    ], spacing=2, expand=True),
                ], spacing=12, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                ft.Container(height=14),
                ft.Row([
                    btn_glow(ft.ElevatedButton(
                        content=ft.Row([ico(ICO_UNLOCK, FONDO, 16),
                            ft.Text("Abrir", size=12, color=FONDO, weight=ft.FontWeight.W_700)],
                            spacing=4, tight=True),
                        bgcolor=VERDE, expand=True,
                        on_click=lambda ev: (on_v_local(ev) if not e["valvula"] else None),
                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10),
                            padding=ft.padding.symmetric(horizontal=12, vertical=10))), VERDE),
                    btn_glow(ft.ElevatedButton(
                        content=ft.Row([ico(ICO_LOCK, FONDO, 16),
                            ft.Text("Cerrar", size=12, color=FONDO, weight=ft.FontWeight.W_700)],
                            spacing=4, tight=True),
                        bgcolor=ROJO, expand=True,
                        on_click=lambda ev: (on_v_local(ev) if e["valvula"] else None),
                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10),
                            padding=ft.padding.symmetric(horizontal=12, vertical=10))), ROJO),
                ], spacing=8),
            ], spacing=0), bgcolor=PANEL_DECO, border_color=vc, padding=14, shadow=True),
            ft.Container(height=8),
            container_deco(ft.Column([
                ft.Text("Historial de operaciones", size=12, color=AZUL, weight=ft.FontWeight.W_700),
                ft.Divider(color=GRIS_CLARO, height=12),
                lista_hist_valvula,
            ], spacing=0), bgcolor=PANEL_DECO, border_color=GRIS_CLARO, padding=10, shadow=True),
            ft.Container(height=20),
        ], spacing=0, scroll=ft.ScrollMode.AUTO),
        padding=ft.padding.symmetric(horizontal=10), expand=True),
    ], spacing=0, expand=True)


# ── Última Fuga ────────────────────────────────────────────────────────────────
def pantalla_ultima_fuga(e, ir):
    """
    Muestra el detalle de la última fuga registrada.
    Si no hay fugas, muestra confirmación de sistema OK.
    Incluye historial de fugas anteriores.
    """
    fugas    = [a for a in e["alertas"] if a.get("tipo") == "fuga"]
    hay_fuga = len(fugas) > 0

    if hay_fuga:
        uf = fugas[0]
        ts = str(uf.get("timestamp", ""))[:19].replace("T", " ")
        resultado_widget = container_deco(ft.Column([
            ft.Row([ico(ICO_WARN, ROJO, 36)], alignment=ft.MainAxisAlignment.CENTER),
            ft.Container(height=8),
            ft.Text("¡FUGA DETECTADA!", size=22, weight=ft.FontWeight.W_900,
                color=ROJO, text_align=ft.TextAlign.CENTER),
            ft.Container(height=6),
            ft.Container(
                content=ft.Text(uf.get("mensaje", ""), size=14, color=BLANCO,
                    text_align=ft.TextAlign.CENTER, weight=ft.FontWeight.W_600),
                bgcolor="#1a0000", border_radius=10,
                padding=ft.padding.symmetric(horizontal=16, vertical=10),
                border=ft.border.all(2, ROJO)),
            ft.Container(height=8),
            ft.Text(f"🕐 {ts}", size=12, color=NARANJA, text_align=ft.TextAlign.CENTER),
            ft.Container(height=12),
            ft.Text("Acciones recomendadas:", size=12, color=GRIS),
            ft.Container(height=6),
            tile(ICO_LOCK,   "1. Cierra la válvula",   "Corta el suministro",  ROJO),
            tile(ICO_SENSOR, "2. Revisa las tuberías", "Busca la fuga física",  NARANJA),
            tile(ICO_CHECK,  "3. Verifica el nivel",   "Confirma pérdida real", VERDE),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4),
            bgcolor="#130a0a", border_color=ROJO, border_width=2, padding=20, shadow=True)
    else:
        resultado_widget = container_deco(ft.Column([
            ft.Row([ico(ICO_SHIELD, VERDE, 40)], alignment=ft.MainAxisAlignment.CENTER),
            ft.Container(height=8),
            ft.Text("Sin fugas detectadas", size=20, weight=ft.FontWeight.W_900,
                color=VERDE, text_align=ft.TextAlign.CENTER),
            ft.Container(height=6),
            ft.Container(
                content=ft.Text("El sistema opera dentro de parámetros normales",
                    size=13, color=BLANCO, text_align=ft.TextAlign.CENTER),
                bgcolor=VERDE_CLARO, border_radius=10,
                padding=ft.padding.symmetric(horizontal=16, vertical=10),
                border=ft.border.all(2, VERDE)),
            ft.Container(height=12),
            ft.Text("✓ Flujo normal   ✓ Nivel estable   ✓ Sin anomalías",
                size=11, color=GRIS, text_align=ft.TextAlign.CENTER),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4),
            bgcolor=VERDE_CLARO, border_color=VERDE, border_width=2, padding=20, shadow=True)

    fugas_list = ft.Column(spacing=6)
    if fugas:
        for f in fugas[:5]:
            ts2 = str(f.get("timestamp", ""))[:19].replace("T", " ")
            fugas_list.controls.append(ft.Container(
                content=ft.Row([
                    ft.Container(content=ico(ICO_WARN, ROJO, 14), bgcolor=ROJO_CLARO,
                        border_radius=6, padding=4, width=26, height=26,
                        alignment=ft.alignment.center),
                    ft.Column([
                        ft.Text(f.get("mensaje", ""), size=11, color=BLANCO,
                            weight=ft.FontWeight.W_600),
                        ft.Text(ts2, size=10, color=GRIS),
                    ], spacing=1, expand=True),
                ], spacing=8, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                bgcolor=GRIS_2, border_radius=8,
                padding=ft.padding.symmetric(horizontal=10, vertical=6),
                border=ft.border.all(1, ROJO)))
    else:
        fugas_list.controls.append(
            ft.Text("Sin historial de fugas", color=GRIS, size=12))

    return ft.Column([
        appbar_widget("Última Fuga", on_back=lambda _: ir("main")),
        ft.Container(content=ft.Column([
            ft.Container(height=8),
            resultado_widget,
            ft.Container(height=10),
            card(ft.Column([
                ft.Text("Historial de fugas", size=12, color=AZUL, weight=ft.FontWeight.W_700),
                ft.Divider(color=GRIS_CLARO, height=12),
                fugas_list,
            ], spacing=0)),
            ft.Container(height=20),
        ], spacing=0, scroll=ft.ScrollMode.AUTO),
        padding=ft.padding.symmetric(horizontal=10), expand=True),
    ], spacing=0, expand=True)
