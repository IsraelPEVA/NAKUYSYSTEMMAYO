# ══════════════════════════════════════════════════════════════════════════════
# screens/splash.py — Splash con switch ON/OFF (Real vs Simulación)
# ══════════════════════════════════════════════════════════════════════════════
import flet as ft
import threading
import time

from theme import (
    FONDO, BLANCO, ROJO, VERDE, TURQUESA, AZUL_CLARO, GRIS,
    mk_img,
)


def pantalla_splash(page, e, ir):
    """
    Splash con:
    - Logo NakuySystem (cae desde arriba) + ✕ + Logo Bioplas (sube)
    - Barra de progreso
    - Switch ON/OFF: ON = hardware real, OFF = simulación
    - Botón Entrar
    """

    # ── Bloque NakuySystem ─────────────────────────────────────────────────────
    logo_nakuy = ft.Container(
        content=ft.Image(src="logo.jpg", width=110, height=110,
            error_content=ft.Icon("water_drop", color=TURQUESA, size=60)),
        width=110, height=110,
        border_radius=ft.border_radius.all(55),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        border=ft.border.all(3, AZUL_CLARO),
        shadow=ft.BoxShadow(blur_radius=32, color="#bb1a8cff",
                            offset=ft.Offset(0,0), spread_radius=6),
    )
    titulo = ft.Text(" ", size=26, weight=ft.FontWeight.W_900,
        color=AZUL_CLARO, text_align=ft.TextAlign.CENTER)
    bloque_nakuy = ft.Column([logo_nakuy, ft.Container(height=8), titulo],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=0,
        opacity=0.0, offset=ft.transform.Offset(0, -0.3),
        animate_opacity=ft.animation.Animation(700, ft.AnimationCurve.EASE_OUT),
        animate_offset=ft.animation.Animation(700, ft.AnimationCurve.EASE_OUT))

    # ── X central ─────────────────────────────────────────────────────────────
    letra_x = ft.Text("✕", size=44, weight=ft.FontWeight.W_900, color=ROJO,
        text_align=ft.TextAlign.CENTER, opacity=0.0,
        animate_opacity=ft.animation.Animation(400, ft.AnimationCurve.EASE_OUT))

    # ── Bloque Bioplas ─────────────────────────────────────────────────────────
    logo_bioplas = ft.Container(
        content=ft.Image(src="logo bioplas.jpg", width=155, height=58,
            error_content=ft.Icon("water", color=VERDE, size=48)),
        width=155, height=58, clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        border_radius=ft.border_radius.all(10), border=ft.border.all(3, VERDE),
        shadow=ft.BoxShadow(blur_radius=32, color="#bb00e676",
                            offset=ft.Offset(0,0), spread_radius=6))
    txt_bioplas = ft.Text("  ", size=22, weight=ft.FontWeight.W_900,
        color=VERDE, text_align=ft.TextAlign.CENTER)
    bloque_bioplas = ft.Column([logo_bioplas, ft.Container(height=8), txt_bioplas],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=0,
        opacity=0.0, offset=ft.transform.Offset(0, 0.3),
        animate_opacity=ft.animation.Animation(700, ft.AnimationCurve.EASE_OUT),
        animate_offset=ft.animation.Animation(700, ft.AnimationCurve.EASE_OUT))

    logo_container = ft.Column(
        [bloque_nakuy, ft.Container(height=12), letra_x,
         ft.Container(height=12), bloque_bioplas],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=0)

    # ── Subtítulo y decoración ─────────────────────────────────────────────────
    subtitulo = ft.Text("M  Ó  V  I  L", size=13, weight=ft.FontWeight.W_300,
        color=AZUL_CLARO, text_align=ft.TextAlign.CENTER, opacity=0.0,
        offset=ft.transform.Offset(0, 0.4),
        animate_opacity=ft.animation.Animation(600, ft.AnimationCurve.EASE_OUT),
        animate_offset=ft.animation.Animation(600, ft.AnimationCurve.EASE_OUT))
    divider_line = ft.Container(width=0, height=2, border_radius=1, bgcolor=TURQUESA,
        animate_size=ft.animation.Animation(500, ft.AnimationCurve.EASE_OUT),
        opacity=0.0, animate_opacity=ft.animation.Animation(300, ft.AnimationCurve.EASE_IN))
    tagline = ft.Text("Sistema inteligente de monitoreo de agua",
        size=11, color=GRIS, text_align=ft.TextAlign.CENTER, italic=True,
        opacity=0.0, animate_opacity=ft.animation.Animation(500, ft.AnimationCurve.EASE_IN))

    # ── Barra de progreso ──────────────────────────────────────────────────────
    progress_bar = ft.ProgressBar(value=0.0, color=TURQUESA,
        bgcolor="#1a2a3a", height=3, border_radius=2)
    barra_cont = ft.Container(content=progress_bar, width=220, opacity=0.0,
        animate_opacity=ft.animation.Animation(400, ft.AnimationCurve.EASE_IN))
    dots = [
        ft.Container(width=7, height=7, border_radius=4, bgcolor=TURQUESA, opacity=0.2,
            animate_opacity=ft.animation.Animation(400, ft.AnimationCurve.EASE_IN_OUT)),
        ft.Container(width=7, height=7, border_radius=4, bgcolor=AZUL_CLARO, opacity=0.2,
            animate_opacity=ft.animation.Animation(400, ft.AnimationCurve.EASE_IN_OUT)),
        ft.Container(width=7, height=7, border_radius=4, bgcolor=VERDE, opacity=0.2,
            animate_opacity=ft.animation.Animation(400, ft.AnimationCurve.EASE_IN_OUT)),
    ]

    # ── Switch ON / OFF ────────────────────────────────────────────────────────
    # Estado guardado en e["modo_real"] — True=hardware real, False=simulación
    modo_real = [e.get("modo_real", False)]

    lbl_on  = ft.Text("ON",  size=11, weight=ft.FontWeight.W_700,
        color=VERDE if modo_real[0] else GRIS)
    lbl_off = ft.Text("OFF", size=11, weight=ft.FontWeight.W_700,
        color=GRIS if modo_real[0] else "#ff9800")
    lbl_desc = ft.Text(
        "Hardware real conectado" if modo_real[0] else "Modo simulación activo",
        size=10, color=VERDE if modo_real[0] else "#ff9800",
        text_align=ft.TextAlign.CENTER, italic=True)
    switch = ft.Switch(
        value=modo_real[0],
        active_color=VERDE,
        inactive_thumb_color="#ff9800",
        inactive_track_color="#2a1800",
    )

    def on_switch(ev):
        modo_real[0]   = switch.value
        e["modo_real"] = switch.value
        lbl_on.color   = VERDE if switch.value else GRIS
        lbl_off.color  = GRIS  if switch.value else "#ff9800"
        lbl_desc.value = "Hardware real conectado" if switch.value else "Modo simulación activo"
        lbl_desc.color = VERDE if switch.value else "#ff9800"
        try: page.update()
        except: pass

    switch.on_change = on_switch

    switch_row = ft.Container(
        content=ft.Column([
            ft.Row([
                lbl_on,
                ft.Container(width=4),
                switch,
                ft.Container(width=4),
                lbl_off,
            ], spacing=0, alignment=ft.MainAxisAlignment.CENTER,
               vertical_alignment=ft.CrossAxisAlignment.CENTER),
            ft.Container(height=4),
            lbl_desc,
        ], spacing=0, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        opacity=0.0,
        animate_opacity=ft.animation.Animation(500, ft.AnimationCurve.EASE_IN),
        padding=ft.padding.symmetric(horizontal=20, vertical=10),
        bgcolor="#0a0a0a",
        border_radius=20,
        border=ft.border.all(1, "#1e2d3d"),
    )

    # ── Botón Entrar ───────────────────────────────────────────────────────────
    btn_entrar = ft.Container(
        content=ft.Container(
            content=ft.Row([
                ft.Icon("water_drop", color=FONDO, size=18),
                ft.Text("  Entrar", size=15, weight=ft.FontWeight.W_700, color=FONDO),
                ft.Icon("arrow_forward", color=FONDO, size=16),
            ], alignment=ft.MainAxisAlignment.CENTER, spacing=4, tight=True),
            bgcolor=TURQUESA, border_radius=30,
            padding=ft.padding.symmetric(horizontal=40, vertical=16),
            shadow=ft.BoxShadow(blur_radius=30, color="#9900e5ff",
                                offset=ft.Offset(0,6), spread_radius=5),
            ink=True,
            on_click=lambda _: ir("bienvenida"),
        ),
        opacity=0.0, offset=ft.transform.Offset(0, 0.5),
        animate_opacity=ft.animation.Animation(600, ft.AnimationCurve.EASE_OUT),
        animate_offset=ft.animation.Animation(600, ft.AnimationCurve.EASE_OUT),
    )

    # ── Layout ─────────────────────────────────────────────────────────────────
    contenido = ft.Column([
        ft.Container(expand=True),
        ft.Row([logo_container], alignment=ft.MainAxisAlignment.CENTER),
        ft.Container(height=18),
        ft.Row([subtitulo], alignment=ft.MainAxisAlignment.CENTER),
        ft.Container(height=10),
        ft.Row([divider_line], alignment=ft.MainAxisAlignment.CENTER),
        ft.Container(height=10),
        ft.Row([tagline], alignment=ft.MainAxisAlignment.CENTER),
        ft.Container(expand=True),
        ft.Row([ft.Row(dots, spacing=8)], alignment=ft.MainAxisAlignment.CENTER),
        ft.Container(height=8),
        ft.Row([barra_cont], alignment=ft.MainAxisAlignment.CENTER),
        ft.Container(expand=True),
        ft.Row([btn_entrar], alignment=ft.MainAxisAlignment.CENTER),
        ft.Container(height=12),
        ft.Row([switch_row], alignment=ft.MainAxisAlignment.CENTER),
        ft.Container(height=30),
    ], spacing=0, expand=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER)

    fondo = ft.Container(expand=True, bgcolor=FONDO,
        content=ft.Stack([ft.Container(expand=True, content=ft.GridView(
            expand=True, runs_count=12, spacing=28, run_spacing=28,
            padding=0, child_aspect_ratio=1,
            controls=[ft.Container(width=2, height=2, border_radius=1, bgcolor="#0d2030")
                      for _ in range(120)]), opacity=0.5)]))

    def animar():
        time.sleep(0.25)
        bloque_nakuy.opacity  = 1.0; bloque_nakuy.offset  = ft.transform.Offset(0,0)
        bloque_bioplas.opacity= 1.0; bloque_bioplas.offset= ft.transform.Offset(0,0)
        try: page.update()
        except: pass
        time.sleep(0.55)
        letra_x.opacity = 1.0
        try: page.update()
        except: pass
        time.sleep(0.20)
        subtitulo.opacity = 1.0; subtitulo.offset = ft.transform.Offset(0,0)
        divider_line.opacity = 1.0; divider_line.width = 70
        tagline.opacity = 1.0
        try: page.update()
        except: pass
        time.sleep(0.35)
        barra_cont.opacity = 1.0
        try: page.update()
        except: pass
        for i in range(15):
            progress_bar.value = (i+1)/15
            for j, d in enumerate(dots): d.opacity = 1.0 if (i%3)==j else 0.15
            try: page.update()
            except: pass
            time.sleep(0.07)
        time.sleep(0.15)
        btn_entrar.opacity = 1.0; btn_entrar.offset = ft.transform.Offset(0,0)
        for d in dots: d.opacity = 0.0
        try: page.update()
        except: pass
        time.sleep(0.2)
        switch_row.opacity = 1.0
        try: page.update()
        except: pass

    threading.Thread(target=animar, daemon=True).start()
    return ft.Container(
        content=ft.Stack([fondo, contenido], expand=True),
        expand=True, bgcolor=FONDO)
