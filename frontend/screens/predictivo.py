# ══════════════════════════════════════════════════════════════════════════════
# screens/predictivo.py — Monitoreo Predictivo (exclusivo NakuySmart)
#
# Modos:
#   🔋 Ahorro     → 10 seg cada 30 min
#   ⚖️ Balanceado → 20 seg cada 20 min
#   🎯 Preciso    → 30 seg cada 10 min (predeterminado)
# ══════════════════════════════════════════════════════════════════════════════
import flet as ft
import threading
import time
import random

from theme import FONDO, BLANCO, GRIS, VERDE, ROJO, NARANJA, AZUL_CLARO, TURQUESA, mk_img

CS      = "#00e5ff"
CS_DARK = "#031a1f"
CS_MID  = "#041e24"
CS_GLO  = "#00e5ff66"

MODOS = [
    {"key":"ahorro",     "label":"Ahorro",     "emoji":"🔋",
     "scan_seg":10, "espera_min":30, "bateria":"~7 días",
     "precision":"Baja",   "color":"#00e676",
     "desc":"10 seg · cada 30 min",
     "tip":"Ideal para maximizar la vida de la batería"},
    {"key":"balanceado", "label":"Balanceado", "emoji":"⚖️",
     "scan_seg":20, "espera_min":20, "bateria":"~5 días",
     "precision":"Media",  "color":CS,
     "desc":"20 seg · cada 20 min",
     "tip":"Balance entre precisión y energía"},
    {"key":"preciso",    "label":"Preciso",    "emoji":"🎯",
     "scan_seg":30, "espera_min":10, "bateria":"~5 días",
     "precision":"Alta",   "color":NARANJA,
     "desc":"30 seg · cada 10 min",
     "tip":"Mayor detalle, más consumo energético",
     "default":True},
]


def pantalla_predictivo(page, e, registrar_accion, ir):

    estado = {
        "modo":          "preciso",
        "escaneando":    False,
        "guardar_histo": True,
    }

    def get_modo():
        return next(m for m in MODOS if m["key"] == estado["modo"])

    # ── Widgets reactivos ──────────────────────────────────────────────────────
    barra_prog    = ft.ProgressBar(value=0.0, height=8, border_radius=4,
                                   bgcolor="#0a2a30", color=CS)
    lbl_estado    = ft.Text("Listo para escanear", size=13, color=CS,
                             weight=ft.FontWeight.W_700,
                             text_align=ft.TextAlign.CENTER)
    lbl_cuenta    = ft.Text("", size=11, color=GRIS,
                             text_align=ft.TextAlign.CENTER)
    lbl_proximo   = ft.Text("", size=10, color=GRIS, italic=True,
                             text_align=ft.TextAlign.CENTER)
    resultado_col = ft.Column(spacing=8, visible=False)
    modos_col     = ft.Column(spacing=8)
    btn_container = ft.Container()

    # ── Switch guardar en historial ────────────────────────────────────────────
    sw_guardar = ft.Switch(
        value=True, active_color=CS,
        inactive_thumb_color=GRIS,
        inactive_track_color="#0a2a30",
        label="", tooltip="Guardar escaneos en el historial",
    )
    sw_guardar.on_change = lambda ev: estado.update({"guardar_histo": sw_guardar.value})

    # ── Tarjeta de modo ────────────────────────────────────────────────────────
    def mk_modo_card(m):
        sel = estado["modo"] == m["key"]
        c   = m["color"]
        return ft.Container(
            content=ft.Row([
                ft.Container(
                    content=ft.Text(m["emoji"], size=22,
                                    text_align=ft.TextAlign.CENTER),
                    bgcolor=CS_DARK, border_radius=12,
                    width=48, height=48, alignment=ft.alignment.center,
                    border=ft.border.all(2 if sel else 1, c),
                    shadow=ft.BoxShadow(blur_radius=14 if sel else 4,
                        color=c+"88" if sel else "#00000000",
                        offset=ft.Offset(0,0), spread_radius=2 if sel else 0),
                ),
                ft.Container(width=10),
                ft.Column([
                    ft.Row([
                        ft.Text(m["label"], size=14,
                            weight=ft.FontWeight.W_900, color=c),
                        ft.Container(width=6),
                        ft.Container(
                            content=ft.Text(m["desc"], size=9,
                                color=FONDO, weight=ft.FontWeight.W_700),
                            bgcolor=c, border_radius=8,
                            padding=ft.padding.symmetric(horizontal=6, vertical=2),
                            visible=sel,
                        ),
                    ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                    ft.Text(m["tip"], size=10, color=GRIS),
                    ft.Row([
                        ft.Text(f"🔋 {m['bateria']}", size=10,
                            color=VERDE if m["key"]=="ahorro" else GRIS),
                        ft.Container(width=10),
                        ft.Text(f"🎯 {m['precision']}", size=10, color=c),
                    ]),
                ], spacing=2, expand=True),
                ft.Icon("radio_button_checked" if sel
                        else "radio_button_unchecked", color=c, size=22),
            ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
            bgcolor=CS_DARK if sel else "#040a0c",
            border_radius=14,
            padding=ft.padding.symmetric(horizontal=14, vertical=12),
            border=ft.border.all(2 if sel else 1,
                                  c if sel else "#0d2a30"),
            shadow=ft.BoxShadow(
                blur_radius=22 if sel else 4,
                color=c+"44" if sel else "#00000000",
                offset=ft.Offset(0, 3), spread_radius=1 if sel else 0),
            on_click=lambda ev, k=m["key"]: seleccionar_modo(k),
            ink=True,
        )

    def seleccionar_modo(key):
        if estado["escaneando"]: return
        estado["modo"] = key
        _rebuild_modos()
        _rebuild_info_cards()
        _rebuild_btn()
        try: page.update()
        except: pass

    def _rebuild_modos():
        modos_col.controls.clear()
        for m in MODOS:
            modos_col.controls.append(mk_modo_card(m))

    # ── Tarjetas de info: estado + tiempos ─────────────────────────────────────
    info_estado_card = ft.Container()   # rectángulo: OK / Problema
    info_tiempo1     = ft.Container()   # tiempo de escaneo
    info_tiempo2     = ft.Container()   # intervalo entre escaneos
    info_row         = ft.Row(spacing=10)

    def _mk_info_estado(ok=True, msg="Sin problemas detectados"):
        color = VERDE if ok else ROJO
        emoji = "✅" if ok else "⚠️"
        return ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Icon("check_circle" if ok else "warning",
                            color=color, size=20),
                    ft.Container(width=6),
                    ft.Text("Estado del Sistema", size=11,
                        color=color, weight=ft.FontWeight.W_700),
                ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
                ft.Container(height=6),
                ft.Text(f"{emoji} {msg}", size=10, color=BLANCO),
            ], spacing=0),
            bgcolor="#031a1f" if ok else "#1a0a06",
            border_radius=12, padding=12, expand=True,
            border=ft.border.all(2, color),
            shadow=ft.BoxShadow(blur_radius=12, color=color+"44",
                offset=ft.Offset(0,2), spread_radius=1),
        )

    def _mk_info_tiempo(label, valor, sublabel, color):
        return ft.Container(
            content=ft.Column([
                ft.Text(label, size=10, color=GRIS),
                ft.Container(height=4),
                ft.Text(valor, size=20, color=color,
                    weight=ft.FontWeight.W_900,
                    text_align=ft.TextAlign.CENTER),
                ft.Text(sublabel, size=9, color=GRIS,
                    text_align=ft.TextAlign.CENTER),
            ], spacing=0, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            bgcolor=CS_DARK, border_radius=12, padding=12, expand=True,
            border=ft.border.all(1.5, color+"88"),
            shadow=ft.BoxShadow(blur_radius=8, color=color+"33",
                offset=ft.Offset(0,2), spread_radius=0),
        )

    def _rebuild_info_cards():
        m = get_modo()
        info_row.controls.clear()
        info_row.controls.append(
            _mk_info_tiempo("⏱ Duración de escaneo",
                f"{m['scan_seg']}s", "por sesión", CS))
        info_row.controls.append(
            _mk_info_tiempo("🔄 Intervalo automático",
                f"{m['espera_min']}min", "entre escaneos", m["color"]))

    # Contenedor del estado (se actualiza al escanear)
    estado_card_wrap = ft.Container(
        content=_mk_info_estado(True, "Sin problemas detectados"),
    )

    # ── Botón iniciar ──────────────────────────────────────────────────────────
    def _mk_btn():
        if estado["escaneando"]:
            return ft.Container(
                content=ft.Row([
                    ft.ProgressRing(width=18, height=18,
                        stroke_width=2, color=CS),
                    ft.Container(width=10),
                    ft.Text("Escaneando...", size=14, color=CS,
                        weight=ft.FontWeight.W_700),
                ], alignment=ft.MainAxisAlignment.CENTER),
                bgcolor=CS_DARK, border_radius=14,
                padding=ft.padding.symmetric(horizontal=20, vertical=16),
                border=ft.border.all(2, CS), expand=True,
            )
        c = get_modo()["color"]
        return ft.Container(
            content=ft.ElevatedButton(
                content=ft.Row([
                    ft.Icon("radar", color=FONDO, size=20),
                    ft.Text("Iniciar Escaneo", size=14,
                        color=FONDO, weight=ft.FontWeight.W_900),
                ], alignment=ft.MainAxisAlignment.CENTER,
                   spacing=8, tight=True),
                bgcolor=c, expand=True,
                on_click=lambda ev: _iniciar_escaneo(),
                style=ft.ButtonStyle(
                    shape=ft.RoundedRectangleBorder(radius=14),
                    padding=ft.padding.symmetric(horizontal=20, vertical=16),
                    elevation=8,
                ),
            ),
            border_radius=14,
            shadow=ft.BoxShadow(blur_radius=20, color=c+"66",
                offset=ft.Offset(0,3), spread_radius=2),
        )

    def _rebuild_btn():
        btn_container.content = _mk_btn()

    # ── Motor del escaneo ──────────────────────────────────────────────────────
    def _iniciar_escaneo():
        if estado["escaneando"]: return
        estado["escaneando"] = True
        resultado_col.visible = False
        lbl_cuenta.value  = ""
        lbl_proximo.value = ""
        _rebuild_btn()
        try: page.update()
        except: pass
        threading.Thread(target=_run_escaneo, daemon=True).start()

    def _run_escaneo():
        m   = get_modo()
        seg = m["scan_seg"]
        lecturas = []

        lbl_estado.value = f"📡 Escaneando... ({seg} seg)"
        lbl_estado.color = CS
        try: page.update()
        except: pass

        for i in range(seg):
            barra_prog.value  = (i+1) / seg
            lbl_cuenta.value  = f"⏱ {seg-i} seg restantes"
            try: page.update()
            except: pass

            # Intento real; si falla → simulación
            try:
                from api.api_client import get_prediccion
                d = get_prediccion(dispositivo_id=1)
                if d:
                    lecturas.append({
                        "nivel": float(d.get("nivel_litros") or e.get("nivel",500)),
                        "flujo": float(d.get("flujo_lpm")   or e.get("flujo",2.0)),
                    })
                else: raise Exception()
            except Exception:
                base_nv = e.get("nivel", 500)
                base_fl = e.get("flujo",  2.0)
                lecturas.append({
                    "nivel": max(0, base_nv + random.uniform(-5, 2)),
                    "flujo": max(0, base_fl + random.uniform(-0.3,0.3)),
                })
            time.sleep(1)

        # ── Análisis ───────────────────────────────────────────────────────────
        estado["escaneando"] = False
        barra_prog.value  = 1.0
        lbl_cuenta.value  = ""

        nv_list = [l["nivel"] for l in lecturas]
        fl_list = [l["flujo"]  for l in lecturas]
        n_prom  = sum(nv_list) / len(nv_list)
        fl_prom = sum(fl_list) / len(fl_list)
        delta   = nv_list[-1] - nv_list[0]

        if abs(delta) < 2:         tendencia = "Estable"
        elif delta < -10:          tendencia = "Consumo alto"
        elif delta < -2:           tendencia = "Consumo moderado"
        else:                      tendencia = "Llenado activo"

        anomalia = "Ninguna"
        ok_sistema = True
        if any(f > 12 for f in fl_list):
            anomalia   = "Flujo alto detectado"
            ok_sistema = False
        if nv_list[-1] < 100:
            anomalia   = "Nivel crítico"
            ok_sistema = False

        consumo_dia = fl_prom * 60 * 24 * 0.3
        dias = n_prom / consumo_dia if consumo_dia > 0 else 99
        pred = f"~{dias:.0f} días de autonomía" if dias < 30 else "Nivel suficiente"

        datos = {
            "ts":          time.strftime("%d/%m %H:%M"),
            "modo_label":  m["label"],
            "modo_color":  m["color"],
            "n_prom":      n_prom,
            "fl_prom":     fl_prom,
            "tendencia":   tendencia,
            "anomalia":    anomalia,
            "prediccion":  pred,
            "ok_24h":      dias >= 1,
            "ok_sistema":  ok_sistema,
        }

        lbl_estado.value  = "✅ Escaneo completado"
        lbl_estado.color  = VERDE
        lbl_proximo.value = f"🔄 Próximo auto en {m['espera_min']} min"

        # Actualizar tarjeta de estado
        msg_estado = "Sin problemas detectados" if ok_sistema else anomalia
        estado_card_wrap.content = _mk_info_estado(ok_sistema, msg_estado)

        # Mostrar resultados
        _mk_resultado(datos)
        resultado_col.visible = True

        # Guardar en historial si switch ON
        if estado["guardar_histo"]:
            _guardar(datos)

        _rebuild_btn()
        try: page.update()
        except: pass

    # ── Resultado ──────────────────────────────────────────────────────────────
    def _fila(emoji, label, valor, color=CS):
        return ft.Container(
            content=ft.Row([
                ft.Text(emoji, size=13),
                ft.Container(width=8),
                ft.Text(label, size=11, color=GRIS, expand=True),
                ft.Text(valor, size=12, color=color,
                    weight=ft.FontWeight.W_700),
            ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
            bgcolor="#030f11", border_radius=8,
            padding=ft.padding.symmetric(horizontal=12, vertical=8),
            border=ft.border.all(1, CS+"22"),
        )

    def _mk_resultado(datos):
        resultado_col.controls.clear()
        c = datos["modo_color"]
        resultado_col.controls.append(ft.Container(
            content=ft.Column([
                # Cabecera
                ft.Row([
                    ft.Container(
                        content=ft.Icon("analytics", color=CS, size=18),
                        bgcolor=CS_MID, border_radius=8, padding=8,
                        border=ft.border.all(1.5, CS),
                        shadow=ft.BoxShadow(blur_radius=10, color=CS_GLO,
                            offset=ft.Offset(0,0), spread_radius=2),
                    ),
                    ft.Container(width=8),
                    ft.Column([
                        ft.Text("Resultado del Escaneo", size=13,
                            color=CS, weight=ft.FontWeight.W_900),
                        ft.Row([
                            ft.Container(
                                content=ft.Text(datos["modo_label"], size=9,
                                    color=FONDO, weight=ft.FontWeight.W_700),
                                bgcolor=c, border_radius=6,
                                padding=ft.padding.symmetric(horizontal=6,vertical=2),
                            ),
                            ft.Container(width=6),
                            ft.Text(f"🕐 {datos['ts']}", size=9, color=GRIS),
                        ], spacing=0),
                    ], spacing=2, expand=True),
                ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
                ft.Container(height=10),
                _fila("💧","Nivel promedio",    f"{datos['n_prom']:.0f} L",  CS),
                ft.Container(height=4),
                _fila("📊","Flujo promedio",    f"{datos['fl_prom']:.2f} L/min", AZUL_CLARO),
                ft.Container(height=4),
                _fila("📉","Tendencia",         datos["tendencia"],
                      VERDE if "Estable" in datos["tendencia"]
                      else (NARANJA if "moderado" in datos["tendencia"].lower()
                      else ROJO)),
                ft.Container(height=4),
                _fila("⚠️","Anomalías",         datos["anomalia"],
                      VERDE if datos["anomalia"]=="Ninguna" else ROJO),
                ft.Container(height=4),
                _fila("🔮","Predicción 24h",    datos["prediccion"],
                      VERDE if datos["ok_24h"] else NARANJA),
                ft.Container(height=12),
                # Botón guardar manual
                ft.ElevatedButton(
                    content=ft.Row([
                        ft.Icon("history_edu", color=FONDO, size=17),
                        ft.Text("Guardar en el historial", size=13,
                            color=FONDO, weight=ft.FontWeight.W_700),
                    ], alignment=ft.MainAxisAlignment.CENTER,
                       spacing=8, tight=True),
                    bgcolor=CS, expand=True,
                    on_click=lambda ev: _guardar(datos),
                    style=ft.ButtonStyle(
                        shape=ft.RoundedRectangleBorder(radius=12),
                        padding=ft.padding.symmetric(horizontal=16, vertical=14),
                        elevation=6,
                    ),
                ),
            ], spacing=0),
            bgcolor=CS_DARK, border_radius=16, padding=14,
            border=ft.border.all(2, CS),
            shadow=ft.BoxShadow(blur_radius=22, color=CS_GLO,
                offset=ft.Offset(0,4), spread_radius=2),
        ))

    def _guardar(datos):
        registrar_accion(
            "accion",
            f"Escaneo Predictivo · {datos['modo_label']}",
            f"Nivel: {datos['n_prom']:.0f}L · "
            f"Flujo: {datos['fl_prom']:.1f} L/min · "
            f"{datos['tendencia']} · {datos['prediccion']}",
            CS,
        )
        lbl_estado.value = "✅ Guardado en el historial"
        lbl_estado.color = VERDE
        try: page.update()
        except: pass
        time.sleep(1.5)
        lbl_estado.value = "Escaneo completado"
        lbl_estado.color = CS
        try: page.update()
        except: pass

    # ── Construir pantalla ─────────────────────────────────────────────────────
    _rebuild_modos()
    _rebuild_info_cards()
    _rebuild_btn()

    contenido = ft.Column(
        scroll=ft.ScrollMode.AUTO,
        spacing=12,
        controls=[
            # Encabezado
            ft.Container(
                content=ft.Row([
                    ft.Container(
                        content=ft.Icon("radar", color=CS, size=22),
                        bgcolor=CS_MID, border_radius=12, padding=10,
                        border=ft.border.all(2, CS),
                        shadow=ft.BoxShadow(blur_radius=14, color=CS_GLO,
                            offset=ft.Offset(0,0), spread_radius=3),
                    ),
                    ft.Container(width=10),
                    ft.Column([
                        ft.Text("Monitoreo Predictivo", size=15,
                            weight=ft.FontWeight.W_900, color=CS),
                        ft.Text("Análisis inteligente del tinaco", size=10, color=GRIS),
                    ], spacing=2, expand=True),
                    ft.Text("🧠", size=20),
                ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
                padding=ft.padding.only(bottom=4),
            ),

            # Línea turquesa
            ft.Container(height=2, border_radius=1,
                gradient=ft.LinearGradient(
                    begin=ft.alignment.center_left,
                    end=ft.alignment.center_right,
                    colors=[CS, "#004a52", CS_DARK],
                ),
            ),

            # ── Tarjeta de estado del sistema ──────────────────────────────────
            estado_card_wrap,

            # ── Tarjetas de tiempo ──────────────────────────────────────────────
            info_row,

            # ── Selector de modo ───────────────────────────────────────────────
            ft.Container(
                content=ft.Column([
                    ft.Text("Modo de escaneo", size=12, color=CS,
                        weight=ft.FontWeight.W_700),
                    ft.Container(height=8),
                    modos_col,
                ], spacing=0),
                bgcolor="#020c0e", border_radius=14, padding=12,
                border=ft.border.all(1.5, CS+"44"),
            ),

            # ── Switch guardar + descripción ────────────────────────────────────
            ft.Container(
                content=ft.Row([
                    ft.Column([
                        ft.Text("Registrar en historial", size=12,
                            color=BLANCO, weight=ft.FontWeight.W_700),
                        ft.Text("Ahorra energía si está OFF",
                            size=10, color=GRIS),
                    ], spacing=2, expand=True),
                    ft.Row([
                        ft.Text("OFF", size=11, color=GRIS),
                        sw_guardar,
                        ft.Text("ON", size=11, color=CS,
                            weight=ft.FontWeight.W_700),
                    ], spacing=4, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
                bgcolor=CS_DARK, border_radius=12, padding=12,
                border=ft.border.all(1, CS+"44"),
            ),

            # ── Panel de progreso ───────────────────────────────────────────────
            ft.Container(
                content=ft.Column([
                    lbl_estado,
                    ft.Container(height=8),
                    barra_prog,
                    ft.Container(height=4),
                    lbl_cuenta,
                    lbl_proximo,
                ], spacing=0,
                   horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                bgcolor=CS_DARK, border_radius=14,
                padding=ft.padding.symmetric(horizontal=16, vertical=14),
                border=ft.border.all(1.5, CS+"55"),
            ),

            # ── Botón iniciar ───────────────────────────────────────────────────
            btn_container,

            # ── Resultados (ocultos hasta que hay escaneo) ──────────────────────
            resultado_col,

            ft.Container(height=16),
        ],
    )

    # ── AppBar ─────────────────────────────────────────────────────────────────
    appbar = ft.Container(
        content=ft.Row([
            ft.Container(
                content=ft.Icon("arrow_back", color=BLANCO, size=20),
                on_click=lambda _: ir("main"),
                padding=4, border_radius=20, ink=True,
            ),
            ft.Container(width=4),
            ft.Container(content=mk_img("logo.jpg", 26, 26),
                width=26, height=26,
                border_radius=ft.border_radius.all(13),
                clip_behavior=ft.ClipBehavior.ANTI_ALIAS),
            ft.Container(width=8),
            ft.Text("Monitoreo Predictivo", size=15,
                weight=ft.FontWeight.W_900, color=CS, expand=True),
            ft.Container(
                content=ft.Text("🧠 NakuySmart", size=10,
                    color=CS, weight=ft.FontWeight.W_700),
                bgcolor=CS+"22", border_radius=10,
                padding=ft.padding.symmetric(horizontal=8, vertical=4),
                border=ft.border.all(1, CS),
            ),
        ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        bgcolor=CS_DARK,
        padding=ft.padding.symmetric(horizontal=12, vertical=10),
        border=ft.border.only(bottom=ft.BorderSide(2, CS)),
        shadow=ft.BoxShadow(blur_radius=12, color=CS_GLO,
            offset=ft.Offset(0,3), spread_radius=1),
    )

    return ft.Column([
        appbar,
        ft.Container(
            content=contenido,
            padding=ft.padding.symmetric(horizontal=12),
            expand=True,
        ),
    ], spacing=0, expand=True)
