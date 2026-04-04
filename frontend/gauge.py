# ══════════════════════════════════════════════════════════════════════════════
# gauge.py — Tinaco SVG con nivel de agua animado
# Forma visual de tinaco cilíndrico con agua que sube/baja según el nivel
# ══════════════════════════════════════════════════════════════════════════════
import math, os, tempfile

_gauge_file = None

def gauge_color(pct):
    if pct < 0.2: return "#ff3d57"
    if pct < 0.5: return "#ff9800"
    return "#00e5ff"

def generar_gauge(pct, nivel, cap=1000.0, size=180):
    global _gauge_file
    pct = max(0.0, min(1.0, pct))
    c   = gauge_color(pct)
    c2  = gauge_color(pct).replace("ff","aa")  # color más tenue para ola

    # Dimensiones del tinaco
    W, H   = size, size
    mx, my = 16, 10          # margen horizontal, vertical superior
    bm     = 18              # margen inferior (base)
    tw     = W - mx*2        # ancho del tinaco
    th     = H - my - bm     # alto del tinaco
    tx     = mx              # x izquierda
    ty     = my              # y superior
    cr     = 8               # radio de esquinas

    # Nivel de agua dentro del tinaco
    water_h   = th * pct
    water_y   = ty + th - water_h  # y donde empieza el agua
    water_bot = ty + th            # y fondo del tinaco

    # Porcentaje texto
    pct_txt = f"{pct*100:.0f}%"
    lit_txt = f"{nivel:.0f} L"
    cap_txt = f"/{cap:.0f}L"

    # Ola superior del agua (efecto wave con path SVG)
    wc = tx + tw/2   # centro x
    if pct > 0.01:
        wave_amp = min(6, water_h * 0.15)
        wy = water_y
        wave = (
            f"M{tx},{wy+wave_amp} "
            f"Q{tx+tw*0.25},{wy-wave_amp} {tx+tw*0.5},{wy} "
            f"Q{tx+tw*0.75},{wy+wave_amp} {tx+tw},{wy} "
            f"L{tx+tw},{water_bot} L{tx},{water_bot} Z"
        )
        # Segunda ola (offset)
        wave2 = (
            f"M{tx},{wy} "
            f"Q{tx+tw*0.25},{wy+wave_amp*0.7} {tx+tw*0.5},{wy-wave_amp*0.5} "
            f"Q{tx+tw*0.75},{wy-wave_amp} {tx+tw},{wy+wave_amp*0.3} "
            f"L{tx+tw},{water_bot} L{tx},{water_bot} Z"
        )
    else:
        wave  = ""
        wave2 = ""

    # Burbujitas decorativas dentro del agua
    bubbles = ""
    if pct > 0.05:
        for bx, by, br in [
            (tx+tw*0.3, water_y+water_h*0.6, 3),
            (tx+tw*0.6, water_y+water_h*0.4, 2),
            (tx+tw*0.45, water_y+water_h*0.75, 2.5),
        ]:
            bubbles += (f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="{br}" '
                        f'fill="none" stroke="{c}" stroke-width="1" opacity="0.4"/>')

    # Marcas de nivel (líneas horizontales dentro del tinaco)
    marcas = ""
    for lvl in [0.25, 0.5, 0.75]:
        my_ = ty + th * (1 - lvl)
        marcas += (f'<line x1="{tx+4}" y1="{my_:.0f}" x2="{tx+tw-4}" y2="{my_:.0f}" '
                   f'stroke="#1e2d3d" stroke-width="1" stroke-dasharray="3,4"/>')

    # Tapa del tinaco (elipse superior)
    ex  = tx + tw/2
    ey  = ty
    erx = tw/2
    ery = 6

    svg = f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
  <!-- Fondo -->
  <rect width="{W}" height="{H}" fill="#0d0d0d"/>

  <!-- Sombra del tinaco -->
  <rect x="{tx+2}" y="{ty+4}" width="{tw}" height="{th}" rx="{cr}" ry="{cr}"
        fill="#000" opacity="0.4"/>

  <!-- Cuerpo del tinaco (fondo oscuro) -->
  <rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="{cr}" ry="{cr}"
        fill="#0a1628" stroke="#1e2d3d" stroke-width="1.5"/>

  <!-- Marcas de nivel -->
  {marcas}

  <!-- Agua (ola 2 más tenue) -->
  {"<path d='" + wave2 + f"' fill='{c}' opacity='0.2' clip-path='url(#tank-clip)'/>" if wave2 else ""}

  <!-- Agua (ola principal) -->
  {"<path d='" + wave + f"' fill='{c}' opacity='0.55' clip-path='url(#tank-clip)'/>" if wave else ""}

  <!-- ClipPath del tinaco para el agua -->
  <defs>
    <clipPath id="tank-clip">
      <rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="{cr}" ry="{cr}"/>
    </clipPath>
    <linearGradient id="tank-grad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.05"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <!-- Burbujas dentro del agua -->
  {bubbles}

  <!-- Brillo lateral del tinaco -->
  <rect x="{tx}" y="{ty}" width="10" height="{th}" rx="{cr}" ry="0"
        fill="url(#tank-grad)"/>

  <!-- Contorno del cuerpo -->
  <rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="{cr}" ry="{cr}"
        fill="none" stroke="{c}" stroke-width="1.8" opacity="0.8"/>

  <!-- Tapa superior (elipse) -->
  <ellipse cx="{ex:.0f}" cy="{ey}" rx="{erx:.0f}" ry="{ery}"
           fill="#0d1e30" stroke="{c}" stroke-width="1.5" opacity="0.9"/>

  <!-- Tubo/válvula superior -->
  <rect x="{ex-5:.0f}" y="{ty-10}" width="10" height="12"
        fill="#0a1628" stroke="{c}" stroke-width="1.2" rx="2"/>

  <!-- Base del tinaco -->
  <rect x="{tx+8}" y="{ty+th}" width="{tw-16}" height="{bm-4}"
        fill="#0a1628" stroke="{c}" stroke-width="1.2" rx="4"/>
  <rect x="{tx+4}" y="{ty+th+bm-8}" width="{tw-8}" height="5"
        fill="#1e2d3d" rx="2"/>

  <!-- Texto porcentaje -->
  <text x="{W//2}" y="{ty + th//2 - 4}" text-anchor="middle" dominant-baseline="middle"
        font-family="Arial,sans-serif" font-size="{int(size*0.13)}" font-weight="bold"
        fill="{c if pct > 0 else '#7a8ba0'}">{pct_txt}</text>

  <!-- Texto litros -->
  <text x="{W//2}" y="{ty + th//2 + int(size*0.12)}" text-anchor="middle"
        font-family="Arial,sans-serif" font-size="{int(size*0.056)}" fill="#7a8ba0">
    {lit_txt}<tspan font-size="{int(size*0.045)}" fill="#3a4a5a">{cap_txt}</tspan>
  </text>

  <!-- Indicador de nivel lateral (barra fina a la derecha) -->
  <rect x="{tx+tw+4}" y="{ty}" width="4" height="{th}"
        fill="#1e2d3d" rx="2"/>
  <rect x="{tx+tw+4}" y="{water_y:.0f}" width="4" height="{water_h:.0f}"
        fill="{c}" rx="2" opacity="0.9"/>
</svg>'''

    if _gauge_file is None:
        fd, path = tempfile.mkstemp(suffix=".svg", prefix="nakuy_tinaco_")
        os.close(fd)
        _gauge_file = path
    with open(_gauge_file, "w", encoding="utf-8") as f:
        f.write(svg)
    return _gauge_file
