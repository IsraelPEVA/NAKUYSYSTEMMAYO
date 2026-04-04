# ══════════════════════════════════════════════════════════════════════════════
# screens/auth.py — Pantallas de autenticación
#   - pantalla_bienvenida : elige entre login o registro
#   - pantalla_login      : formulario de inicio de sesión
#   - pantalla_registro   : formulario de creación de cuenta
# ══════════════════════════════════════════════════════════════════════════════
import flet as ft

from theme import (
    AZUL, AZUL_CLARO, FONDO, BLANCO, ROJO, VERDE, VERDE_CLARO,
    TURQUESA, GRIS, GRIS_CLARO, PANEL, PANEL_DECO,
    ICO_USER, ICO_KEY, ICO_ADD, ICO_CHECK,
    ico, mk_img, sombra, btn_glow, container_deco, btn_primario,
)


# ── Bienvenida ─────────────────────────────────────────────────────────────────
def pantalla_bienvenida(ir):
    """
    Pantalla intermedia entre la splash y el login.
    Muestra dos botones grandes: Iniciar sesión y Registrarme.
    """
    return ft.Column([
        ft.Container(expand=True),
        ft.Row([ft.Container(
            content=mk_img("logo.jpg", 80, 80), width=80, height=80,
            border_radius=ft.border_radius.all(40),
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            border=ft.border.all(3, AZUL_CLARO),
            shadow=ft.BoxShadow(blur_radius=28, color="#aa1a8cff",
                                offset=ft.Offset(0, 0), spread_radius=5),
        )], alignment=ft.MainAxisAlignment.CENTER),

        ft.Container(height=16),
        ft.Text("NakuySystem", size=26, weight=ft.FontWeight.W_900,
            color=TURQUESA, text_align=ft.TextAlign.CENTER),
        ft.Text("✕  BIOPLAS", size=20, weight=ft.FontWeight.W_700,
            color=BLANCO, text_align=ft.TextAlign.CENTER),
        ft.Container(height=8),
        ft.Text("¿Qué deseas hacer?", size=14, color=GRIS,
            text_align=ft.TextAlign.CENTER),
        ft.Container(height=32),

        # Botón Iniciar sesión (azul)
        btn_glow(container_deco(ft.Column([
            ft.Row([
                ft.Container(content=ico(ICO_USER, AZUL, 28), bgcolor="#0a1628",
                    border_radius=14, padding=12, width=56, height=56,
                    alignment=ft.alignment.center),
                ft.Column([
                    ft.Text("Iniciar sesión", size=16, weight=ft.FontWeight.W_900, color=BLANCO),
                    ft.Text("Accede a tu cuenta existente", size=11, color=GRIS),
                ], spacing=2, expand=True),
                ico("chevron_right", AZUL, 20),
            ], spacing=14, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        ], spacing=0), bgcolor="#0d2040", border_color=AZUL, border_width=2,
            padding=18, shadow=True, on_click=lambda _: ir("login")), AZUL, 16),

        ft.Container(height=14),

        # Botón Registrarme (verde)
        btn_glow(container_deco(ft.Column([
            ft.Row([
                ft.Container(content=ico(ICO_ADD, VERDE, 28), bgcolor=VERDE_CLARO,
                    border_radius=14, padding=12, width=56, height=56,
                    alignment=ft.alignment.center),
                ft.Column([
                    ft.Text("Registrarme", size=16, weight=ft.FontWeight.W_900, color=BLANCO),
                    ft.Text("Crea una cuenta nueva", size=11, color=GRIS),
                ], spacing=2, expand=True),
                ico("chevron_right", VERDE, 20),
            ], spacing=14, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        ], spacing=0), bgcolor=VERDE_CLARO, border_color=VERDE, border_width=2,
            padding=18, shadow=True, on_click=lambda _: ir("registro")), VERDE, 16),

        ft.Container(expand=True),
        ft.TextButton("← Regresar", on_click=lambda _: ir("splash"),
            style=ft.ButtonStyle(color=GRIS)),
        ft.Container(height=20),
    ], spacing=0, expand=True,
       horizontal_alignment=ft.CrossAxisAlignment.CENTER,
       scroll=ft.ScrollMode.AUTO)


# ── Login ─────────────────────────────────────────────────────────────────────
def pantalla_login(page: ft.Page, users: dict, e: dict,
                   registrar_accion, ir):
    """
    Formulario de inicio de sesión.
    Valida usuario y contraseña contra el dict users (cargado de usuarios.json).
    Si es correcto → va a seleccionar_prototipo.
    """
    txt_user = ft.TextField(label="Usuario", hint_text="Tu nombre de usuario",
        border_color=GRIS_CLARO, focused_border_color=AZUL, color=BLANCO,
        label_style=ft.TextStyle(color=GRIS), bgcolor=PANEL, border_radius=10,
        prefix_icon=ICO_USER, text_size=13)
    txt_pass = ft.TextField(label="Contraseña", hint_text="••••••••",
        password=True, can_reveal_password=True,
        border_color=GRIS_CLARO, focused_border_color=AZUL, color=BLANCO,
        label_style=ft.TextStyle(color=GRIS), bgcolor=PANEL, border_radius=10,
        prefix_icon=ICO_KEY, text_size=13)
    msg = ft.Text("", color=ROJO, size=11, text_align=ft.TextAlign.CENTER)

    def on_login(ev):
        u = (txt_user.value or "").strip()
        p = (txt_pass.value or "").strip()
        if not u or not p:
            msg.value = "Completa todos los campos"; page.update(); return
        if u not in users:
            msg.value = "Usuario no encontrado"; page.update(); return
        if users[u]["password"] != p:
            msg.value = "Contraseña incorrecta"; page.update(); return
        e["usuario"] = u
        e["tinacos"] = users[u].get("tinacos", [{"nombre": "Tinaco 1", "cap": 1000}])
        registrar_accion("sesion", "Sesión iniciada", f"Usuario: {u}", VERDE)
        ir("seleccionar_prototipo")  # → pantalla_seleccionar_prototipo

    return ft.Column([
        ft.Container(height=30),
        ft.Row([ft.Container(content=mk_img("logo.jpg", 60, 60), width=60, height=60,
            border_radius=ft.border_radius.all(30), clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            border=ft.border.all(2, AZUL_CLARO),
            shadow=ft.BoxShadow(blur_radius=22, color="#aa1a8cff",
                                offset=ft.Offset(0, 0), spread_radius=4))],
            alignment=ft.MainAxisAlignment.CENTER),
        ft.Container(height=10),
        ft.Text("Iniciar sesión", size=22, weight=ft.FontWeight.W_900,
            color=TURQUESA, text_align=ft.TextAlign.CENTER),
        ft.Container(height=20),
        container_deco(ft.Column([
            txt_user, ft.Container(height=8),
            txt_pass, ft.Container(height=4),
            msg,      ft.Container(height=10),
            btn_glow(btn_primario("Entrar", ICO_CHECK, FONDO, VERDE, on_login), VERDE),
        ], spacing=0), bgcolor=PANEL_DECO, border_color=AZUL_CLARO,
            border_width=2, padding=20, shadow=True),
        ft.Container(height=12),
        ft.TextButton("← Regresar", on_click=lambda _: ir("bienvenida"),
            style=ft.ButtonStyle(color=GRIS)),
    ], spacing=0, expand=True,
       horizontal_alignment=ft.CrossAxisAlignment.CENTER,
       scroll=ft.ScrollMode.AUTO)


# ── Registro ──────────────────────────────────────────────────────────────────
def pantalla_registro(page: ft.Page, users: dict, e: dict,
                      save_users, push_notif, registrar_accion, ir):
    """
    Formulario de creación de cuenta nueva.
    Guarda el usuario en usuarios.json y va a seleccionar_prototipo.
    """
    txt_user  = ft.TextField(label="Nombre de usuario",
        border_color=GRIS_CLARO, focused_border_color=AZUL, color=BLANCO,
        label_style=ft.TextStyle(color=GRIS), bgcolor=PANEL, border_radius=10,
        prefix_icon=ICO_USER, text_size=13)
    txt_pass  = ft.TextField(label="Contraseña", password=True, can_reveal_password=True,
        border_color=GRIS_CLARO, focused_border_color=AZUL, color=BLANCO,
        label_style=ft.TextStyle(color=GRIS), bgcolor=PANEL, border_radius=10,
        prefix_icon=ICO_KEY, text_size=13)
    txt_pass2 = ft.TextField(label="Confirmar contraseña", password=True, can_reveal_password=True,
        border_color=GRIS_CLARO, focused_border_color=AZUL, color=BLANCO,
        label_style=ft.TextStyle(color=GRIS), bgcolor=PANEL, border_radius=10,
        prefix_icon=ICO_KEY, text_size=13)
    msg = ft.Text("", color=ROJO, size=11, text_align=ft.TextAlign.CENTER)

    def on_registro(ev):
        u  = (txt_user.value  or "").strip()
        p  = (txt_pass.value  or "").strip()
        p2 = (txt_pass2.value or "").strip()
        if not u or not p:
            msg.value = "Completa todos los campos"; page.update(); return
        if len(p) < 4:
            msg.value = "Mín. 4 caracteres"; page.update(); return
        if p != p2:
            msg.value = "Las contraseñas no coinciden"; page.update(); return
        if u in users:
            msg.value = "Ese usuario ya existe"; page.update(); return
        users[u] = {"password": p, "tinacos": [{"nombre": "Mi Tinaco", "cap": 1000}]}
        save_users(users)
        e["usuario"] = u
        e["tinacos"] = users[u]["tinacos"]
        push_notif("Bienvenido", f"Cuenta creada para {u}", VERDE, "info")
        registrar_accion("sesion", "Cuenta creada", f"Nuevo usuario: {u}", VERDE)
        ir("seleccionar_prototipo")  # → pantalla_seleccionar_prototipo

    return ft.Column([
        ft.Container(height=30),
        ft.Row([ft.Container(content=mk_img("logo.jpg", 50, 50), width=50, height=50,
            border_radius=ft.border_radius.all(25),
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS)],
            alignment=ft.MainAxisAlignment.CENTER),
        ft.Container(height=10),
        ft.Text("Crear cuenta", size=22, weight=ft.FontWeight.W_900,
            color=TURQUESA, text_align=ft.TextAlign.CENTER),
        ft.Container(height=20),
        container_deco(ft.Column([
            txt_user,  ft.Container(height=6),
            txt_pass,  ft.Container(height=6),
            txt_pass2, ft.Container(height=4),
            msg,       ft.Container(height=10),
            btn_glow(btn_primario("Crear cuenta", ICO_CHECK, FONDO, VERDE, on_registro), VERDE),
        ], spacing=0), bgcolor=PANEL_DECO, border_color=AZUL_CLARO,
            border_width=2, padding=20, shadow=True),
        ft.Container(height=12),
        ft.TextButton("← Regresar", on_click=lambda _: ir("bienvenida"),
            style=ft.ButtonStyle(color=GRIS)),
    ], spacing=0, expand=True,
       horizontal_alignment=ft.CrossAxisAlignment.CENTER,
       scroll=ft.ScrollMode.AUTO)
