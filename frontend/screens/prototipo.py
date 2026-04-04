# ══════════════════════════════════════════════════════════════════════════════
# screens/prototipo.py — Selección de prototipo
#
# Comportamiento según modo ON/OFF:
#
#  OFF (simulación):
#    → Animación cosmética de "emparejamiento" y entra directo a la app
#
#  ON (hardware real):
#    → Intenta conectarse al Orange Pi vía HTTP (GET /api/nivel)
#    → Animación real de búsqueda de señal
#    → Si no responde en 5 seg → pantalla de ERROR con botón "Reintentar"
#    → Si responde → acceso completo según permisos del prototipo
#
# Sin espacios en blanco: la pantalla es exactamente encabezado + 3 tarjetas
# + panel animación + botón confirmar. Nada más.
# ══════════════════════════════════════════════════════════════════════════════
import flet as ft
import threading
import time

from permisos import INFO_PROTO
from theme import (
    AZUL, AZUL_CLARO, TURQUESA, FONDO, BLANCO, ROJO, VERDE,
    NARANJA, GRIS, PANEL_OSC,
    ico, mk_img, btn_glow,
)

PROTO_ORDER = ["Nakuy", "NakuyAdvanced", "NakuySmart"]


def pantalla_seleccionar_prototipo(page, e, registrar_accion, ir):

    def get_color():
        return INFO_PROTO.get(e["prototipo"], {}).get("color", AZUL)

    modo_real = e.get("modo_real", False)

    # ══════════════════════════════════════════════════════════════════════════
    # WIDGETS DE ESTADO  (se actualizan desde hilos)
    # ══════════════════════════════════════════════════════════════════════════
    anim_txt  = ft.Text("", size=13, weight=ft.FontWeight.W_700,
                        text_align=ft.TextAlign.CENTER, color=BLANCO)
    anim_prog = ft.ProgressBar(value=0.0, height=5, border_radius=3,
                               bgcolor="#1a1a1a", color=AZUL)
    anim_panel = ft.Container(
        content=ft.Column([
            anim_txt,
            ft.Container(height=8),
            anim_prog,
        ], spacing=0, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        bgcolor="#050505", border_radius=14,
        padding=ft.padding.symmetric(horizontal=20, vertical=14),
        border=ft.border.all(1.5, AZUL),
        visible=False,
        opacity=0.0,
        animate_opacity=ft.animation.Animation(300, ft.AnimationCurve.EASE_OUT),
    )

    # Panel de error (solo modo ON cuando no encuentra el prototipo)
    error_panel = ft.Container(visible=False)

    # ══════════════════════════════════════════════════════════════════════════
    # APPBAR
    # ══════════════════════════════════════════════════════════════════════════
    appbar = ft.Container(
        content=ft.Row([
            ft.Container(content=mk_img("logo.jpg", 28, 28), width=28, height=28,
                border_radius=ft.border_radius.all(14),
                clip_behavior=ft.ClipBehavior.ANTI_ALIAS),
            ft.Text("Seleccionar prototipo", size=16,
                weight=ft.FontWeight.W_900, color=BLANCO, expand=True),
            # Indicador de modo ON/OFF
            ft.Container(
                content=ft.Text(
                    "🟢 REAL" if modo_real else "🟡 SIM",
                    size=10, weight=ft.FontWeight.W_700,
                    color=VERDE if modo_real else NARANJA,
                ),
                bgcolor="#0a0a0a", border_radius=10,
                padding=ft.padding.symmetric(horizontal=8, vertical=4),
                border=ft.border.all(1, VERDE if modo_real else NARANJA),
            ),
        ], spacing=8, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        bgcolor=PANEL_OSC,
        padding=ft.padding.symmetric(horizontal=12, vertical=10),
        border=ft.border.only(bottom=ft.BorderSide(1, AZUL)),
    )

    # ══════════════════════════════════════════════════════════════════════════
    # TARJETA DE PROTOTIPO
    # ══════════════════════════════════════════════════════════════════════════
    def mk_card(nombre):
        info = INFO_PROTO[nombre]
        sel  = e["prototipo"] == nombre
        c    = info["color"]
        bg   = info["color_dark"]
        mid  = info["color_mid"]

        # Lista de features solo si está seleccionado
        features_col = ft.Container()
        if sel:
            features_col = ft.Container(
                content=ft.Column([
                    ft.Row([
                        ft.Text(ic, size=11),
                        ft.Container(width=5),
                        ft.Text(txt, size=10,
                            color=c if ic == "✅" else "#555"),
                    ], spacing=0)
                    for ic, txt in info["features"]
                ], spacing=3),
                padding=ft.padding.only(top=10, left=4),
            )

        return ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Container(
                        content=ft.Text(info["emoji"], size=26,
                            text_align=ft.TextAlign.CENTER),
                        bgcolor=mid, border_radius=14,
                        width=54, height=54, alignment=ft.alignment.center,
                        border=ft.border.all(2, c),
                        shadow=ft.BoxShadow(blur_radius=16, color=c + "88",
                            offset=ft.Offset(0, 0), spread_radius=2),
                    ),
                    ft.Container(width=12),
                    ft.Column([
                        ft.Text(nombre, size=17, weight=ft.FontWeight.W_900, color=c),
                        ft.Text(info["nivel"], size=9, color=c + "aa",
                            weight=ft.FontWeight.W_600),
                        ft.Text(info["desc"], size=10, color=GRIS),
                    ], spacing=1, expand=True),
                    ft.Icon(
                        "check_circle" if sel else "radio_button_unchecked",
                        color=c, size=24,
                    ),
                ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
                features_col,
            ], spacing=0),
            bgcolor=bg,
            border_radius=18,
            padding=ft.padding.symmetric(horizontal=16, vertical=16),
            border=ft.border.all(3 if sel else 1.5, c),
            shadow=ft.BoxShadow(
                blur_radius=32 if sel else 6,
                color=c + "66" if sel else c + "22",
                offset=ft.Offset(0, 3),
                spread_radius=3 if sel else 0,
            ),
            on_click=lambda ev, n=nombre: on_tap_card(n),
            ink=True,
        )

    # ══════════════════════════════════════════════════════════════════════════
    # BOTÓN CONFIRMAR
    # ══════════════════════════════════════════════════════════════════════════
    def mk_btn_confirmar():
        c = get_color()
        return btn_glow(
            ft.ElevatedButton(
                content=ft.Row([
                    ft.Icon("check_circle", color=FONDO, size=20),
                    ft.Text(f"Usar {e['prototipo']}", size=14,
                        color=FONDO, weight=ft.FontWeight.W_900),
                    ft.Icon("arrow_forward", color=FONDO, size=18),
                ], alignment=ft.MainAxisAlignment.CENTER, spacing=10, tight=True),
                bgcolor=c, expand=True,
                on_click=on_confirmar,
                style=ft.ButtonStyle(
                    shape=ft.RoundedRectangleBorder(radius=16),
                    padding=ft.padding.symmetric(horizontal=20, vertical=18),
                    elevation=8,
                ),
            ), c, 16,
        )

    # ══════════════════════════════════════════════════════════════════════════
    # LISTVIEW — sin espacios extra al final
    # ══════════════════════════════════════════════════════════════════════════
    lv = ft.Column(spacing=12, scroll=ft.ScrollMode.AUTO,
                   horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
    # NOTA: NO usamos expand=True para que el ListView tenga solo el alto
    # que necesita y no deje espacio vacío abajo.

    def rebuild_lv():
        c = get_color()
        lv.controls.clear()

        # Encabezado
        lv.controls.append(ft.Container(
            content=ft.Row([
                ft.Container(
                    content=ft.Icon("devices", color=TURQUESA, size=22),
                    bgcolor="#051a28", border_radius=12, padding=10,
                    border=ft.border.all(2, TURQUESA),
                    shadow=ft.BoxShadow(blur_radius=12, color="#6600e5ff",
                        offset=ft.Offset(0, 0), spread_radius=2),
                ),
                ft.Container(width=10),
                ft.Column([
                    ft.Text("¿Qué prototipo vas a usar?",
                        size=15, weight=ft.FontWeight.W_900, color=BLANCO),
                    ft.Text("Selecciona el sistema que corresponde",
                        size=11, color=GRIS),
                ], spacing=2, expand=True),
            ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
            padding=ft.padding.symmetric(vertical=6),
        ))

        # Línea degradada
        lv.controls.append(ft.Container(
            height=2, border_radius=1,
            gradient=ft.LinearGradient(
                begin=ft.alignment.center_left,
                end=ft.alignment.center_right,
                colors=[c, TURQUESA, "#1a4a9f"],
            ),
            margin=ft.margin.only(bottom=4),
        ))

        # Las 3 tarjetas
        for nombre in PROTO_ORDER:
            lv.controls.append(mk_card(nombre))

        # Panel de animación (oculto por defecto)
        lv.controls.append(anim_panel)

        # Panel de error (oculto por defecto)
        lv.controls.append(error_panel)

        # Botón confirmar
        lv.controls.append(ft.Container(height=4))
        lv.controls.append(mk_btn_confirmar())

    # ══════════════════════════════════════════════════════════════════════════
    # LÓGICA DE CONEXIÓN REAL (modo ON)
    # ══════════════════════════════════════════════════════════════════════════
    def intentar_conexion_real(nombre):
        """
        Intenta conectarse al Orange Pi/Raspberry Pi vía HTTP.
        Muestra animación paso a paso. Si falla → muestra error.
        Si éxito → entra a la app.
        """
        info = INFO_PROTO[nombre]
        c    = info["color"]

        # Configurar panel de animación
        anim_prog.color       = c
        anim_prog.value       = 0.0
        anim_txt.color        = c
        anim_panel.border     = ft.border.all(1.5, c)
        anim_panel.visible    = True
        anim_panel.opacity    = 1.0
        error_panel.visible   = False
        try: page.update()
        except: pass

        # Paso 1 — Buscando señal
        anim_txt.value   = f"📡 Buscando señal de {nombre}..."
        anim_prog.value  = 0.15
        try: page.update()
        except: pass
        time.sleep(0.6)

        # Intentar conexión real al backend (Orange Pi)
        from api.api_client import get_nivel
        conectado = False
        for intento in range(3):
            anim_txt.value  = f"🔗 Conectando... (intento {intento+1}/3)"
            anim_prog.value = 0.2 + intento * 0.15
            try: page.update()
            except: pass
            try:
                resultado = get_nivel()
                if resultado is not None:
                    conectado = True
                    break
            except Exception:
                pass
            time.sleep(0.8)

        if not conectado:
            # ── FALLO — mostrar error ──────────────────────────────────────
            anim_panel.opacity = 0.0
            try: page.update()
            except: pass
            time.sleep(0.3)
            anim_panel.visible = False

            error_panel.visible = True
            error_panel.content = ft.Container(
                content=ft.Column([
                    ft.Row([
                        ft.Icon("signal_wifi_off", color=ROJO, size=36),
                    ], alignment=ft.MainAxisAlignment.CENTER),
                    ft.Container(height=10),
                    ft.Text("Error: no se encontró Prototipo",
                        size=15, weight=ft.FontWeight.W_900,
                        color=ROJO, text_align=ft.TextAlign.CENTER),
                    ft.Container(height=6),
                    ft.Text("Asegúrate de que el dispositivo esté\nencendido y en la misma red WiFi.",
                        size=11, color=GRIS, text_align=ft.TextAlign.CENTER),
                    ft.Container(height=14),
                    ft.ElevatedButton(
                        content=ft.Row([
                            ft.Icon("refresh", color=FONDO, size=18),
                            ft.Text("Reintentar", size=13, color=FONDO,
                                weight=ft.FontWeight.W_700),
                        ], spacing=8, tight=True,
                           alignment=ft.MainAxisAlignment.CENTER),
                        bgcolor=ROJO, expand=True,
                        on_click=lambda ev: _reintentar(nombre),
                        style=ft.ButtonStyle(
                            shape=ft.RoundedRectangleBorder(radius=12),
                            padding=ft.padding.symmetric(horizontal=20, vertical=14),
                            elevation=6,
                        ),
                    ),
                ], spacing=0, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                bgcolor="#1a0006",
                border_radius=16,
                padding=ft.padding.symmetric(horizontal=20, vertical=18),
                border=ft.border.all(2, ROJO),
                shadow=ft.BoxShadow(blur_radius=20, color="#aa" + ROJO[1:],
                    offset=ft.Offset(0, 4), spread_radius=2),
            )
            try: page.update()
            except: pass
            return  # No continuar

        # ── ÉXITO — completar animación y entrar ───────────────────────────
        anim_txt.value  = "✅ Verificando permisos..."
        anim_prog.value = 0.75
        try: page.update()
        except: pass
        time.sleep(0.4)

        anim_txt.value  = f"🔓 {nombre} conectado"
        anim_prog.value = 1.0
        try: page.update()
        except: pass
        time.sleep(0.5)

        anim_panel.opacity = 0.0
        try: page.update()
        except: pass
        time.sleep(0.3)
        anim_panel.visible = False
        try: page.update()
        except: pass

        # Entrar a la app
        registrar_accion("sesion", f"Conectado a {nombre}",
                         "Hardware real detectado", c)
        ir("main")

    def _reintentar(nombre):
        """Limpia el error y reintenta la conexión."""
        error_panel.visible = False
        try: page.update()
        except: pass
        threading.Thread(target=intentar_conexion_real,
                         args=(nombre,), daemon=True).start()

    # ══════════════════════════════════════════════════════════════════════════
    # LÓGICA DE ANIMACIÓN COSMÉTICA (modo OFF / simulación)
    # ══════════════════════════════════════════════════════════════════════════
    def animacion_simulacion(nombre):
        """Animación visual sin conexión real."""
        info = INFO_PROTO[nombre]
        c    = info["color"]

        anim_prog.color    = c
        anim_prog.value    = 0.0
        anim_txt.color     = c
        anim_panel.border  = ft.border.all(1.5, c)
        anim_panel.visible = True
        anim_panel.opacity = 1.0
        try: page.update()
        except: pass

        pasos = [
            (f"🔍 Identificando {nombre}...", 0.30, 0.35),
            ("🔗 Vinculando perfil...",        0.60, 0.28),
            ("⚙️ Cargando permisos...",        0.85, 0.25),
            (f"✅ {nombre} listo",             1.00, 0.35),
        ]
        for txt, prog, delay in pasos:
            anim_txt.value  = txt
            anim_prog.value = prog
            try: page.update()
            except: pass
            time.sleep(delay)

        time.sleep(0.2)
        anim_panel.opacity = 0.0
        try: page.update()
        except: pass
        time.sleep(0.3)
        anim_panel.visible = False
        try: page.update()
        except: pass

    # ══════════════════════════════════════════════════════════════════════════
    # HANDLERS
    # ══════════════════════════════════════════════════════════════════════════
    def on_tap_card(nombre):
        """Al tocar una tarjeta: selecciona y lanza animación."""
        e["prototipo"] = nombre
        error_panel.visible = False
        rebuild_lv()
        try: page.update()
        except: pass

        if modo_real:
            threading.Thread(target=intentar_conexion_real,
                             args=(nombre,), daemon=True).start()
        else:
            threading.Thread(target=animacion_simulacion,
                             args=(nombre,), daemon=True).start()

    def on_confirmar(ev):
        """Botón Confirmar — solo disponible en modo simulación."""
        if modo_real:
            # En modo real, confirmar también intenta conectar
            threading.Thread(target=intentar_conexion_real,
                             args=(e["prototipo"],), daemon=True).start()
        else:
            registrar_accion("accion", "Prototipo seleccionado",
                             f"Usando {e['prototipo']}", get_color())
            ir("main")

    # ══════════════════════════════════════════════════════════════════════════
    # CONSTRUIR Y RETORNAR
    # ══════════════════════════════════════════════════════════════════════════
    rebuild_lv()

    # ft.Column con scroll — sin expand, sin espacio vacío
    return ft.Column([
        appbar,
        ft.Container(
            content=lv,
            padding=ft.padding.all(14),
        ),
    ], spacing=0, scroll=ft.ScrollMode.AUTO, expand=True)
