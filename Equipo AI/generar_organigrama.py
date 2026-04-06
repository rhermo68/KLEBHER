# -*- coding: utf-8 -*-
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch

fig, ax = plt.subplots(figsize=(20, 13))
ax.set_xlim(0, 20)
ax.set_ylim(0, 13)
ax.axis('off')
fig.patch.set_facecolor('#F7F9FC')

# Paleta
AZUL_OSC  = '#092A4A'
AZUL_MED  = '#1A4A7A'
AZUL_CLAR = '#2E6DA4'
GRIS_OSC  = '#3A3A3A'
GRIS_MED  = '#6B6B6B'
VERDE     = '#1A6B4A'
VINO      = '#7A1A2E'
MORADO    = '#4A1A7A'
NARANJA   = '#8A4A00'
BLANCO    = '#FFFFFF'
FONDO_C   = '#EAF1FB'

def caja(ax, x, y, w, h, titulo, subtitulo, color_fondo, color_borde, color_texto='white', color_sub='#CCDDEE'):
    rect = FancyBboxPatch((x - w/2, y - h/2), w, h,
                          boxstyle="round,pad=0.05",
                          facecolor=color_fondo,
                          edgecolor=color_borde,
                          linewidth=2.5,
                          zorder=3)
    ax.add_patch(rect)
    ax.text(x, y + 0.12, titulo,
            ha='center', va='center', fontsize=10.5, fontweight='bold',
            color=color_texto, zorder=4)
    ax.text(x, y - 0.22, subtitulo,
            ha='center', va='center', fontsize=7.8,
            color=color_sub, zorder=4, style='italic')

def linea(ax, x1, y1, x2, y2, color='#AABCCC', lw=1.5):
    ax.plot([x1, x2], [y1, y2], color=color, linewidth=lw, zorder=1)

def linea_curva(ax, x1, y1, x2, y2, color='#AABCCC', lw=1.5):
    mid_y = (y1 + y2) / 2
    ax.plot([x1, x1, x2, x2], [y1, mid_y, mid_y, y2],
            color=color, linewidth=lw, zorder=1)

# ─── TÍTULO ───────────────────────────────────────────────────────────────────
ax.text(10, 12.4, 'Equipo Klebher', ha='center', va='center',
        fontsize=20, fontweight='bold', color=AZUL_OSC)
ax.text(10, 11.95, 'Estructura organizacional · 2026', ha='center', va='center',
        fontsize=11, color=GRIS_MED, style='italic')

# ─── KLEBHER (Orquestador) ────────────────────────────────────────────────────
KX, KY = 10, 11.1
caja(ax, KX, KY, 3.2, 0.75, 'KLEBHER', 'Orquestador', AZUL_OSC, '#051824')

# ─── NIVEL 1: 5 grupos bajo Klebher ──────────────────────────────────────────
# Posiciones x de los 10 agentes (distribuidos en 2 filas)
# Fila A (y=8.8): Hal, Marvin, Asimov, Samantha, Lucy
# Fila B (y=6.2): Yarvis, Spielberg, Jobs, Eva, Wall-E

grupos_A = [
    (2.0,  9.2, 'HAL',       'RRHH',                          AZUL_MED,  '#0D2D4A'),
    (5.0,  9.2, 'MARVIN',    'Investigador Senior',            AZUL_CLAR, '#1A3D5A'),
    (8.5,  9.2, 'ASIMOV',    'Investigador Académico',         VERDE,     '#0F3D25'),
    (12.0, 9.2, 'SAMANTHA',  'Estratega de Posicionamiento',   MORADO,    '#2D0F4A'),
    (16.5, 9.2, 'LUCY',      'Brand & Copy Strategist',        VINO,      '#4A0F1F'),
]

grupos_B = [
    (2.0,  6.5, 'YARVIS',    'Growth & Marketing LATAM',       NARANJA,   '#4A2500'),
    (5.5,  6.5, 'SPIELBERG', 'Guionista de Edutainment',       '#2E5A1A', '#163008'),
    (9.0,  6.5, 'JOBS',      'Presentation Designer',          '#5A3A1A', '#2D1A08'),
    (12.5, 6.5, 'EVA',       'Web & UX Designer',              '#1A5A5A', '#0A2D2D'),
    (16.5, 6.5, 'WALL-E',    'Archivista y Organizador',       GRIS_OSC,  '#1A1A1A'),
]

W, H = 2.8, 0.72

# Línea base desde Klebher
LINEA_Y = 10.72
ax.plot([KX, KX], [KY - 0.37, LINEA_Y], color='#AABCCC', linewidth=2, zorder=1)

# Línea horizontal que conecta todos
todos_x = [g[0] for g in grupos_A + grupos_B]
ax.plot([min(todos_x) - 0.2, max(todos_x) + 0.2], [LINEA_Y, LINEA_Y],
        color='#AABCCC', linewidth=1.5, zorder=1)

# Líneas bajando a cada agente y cajas — Fila A
for (x, y, nom, sub, cf, cb) in grupos_A:
    ax.plot([x, x], [LINEA_Y, y + H/2 + 0.05], color='#AABCCC', linewidth=1.5, zorder=1)
    caja(ax, x, y, W, H, nom, sub, cf, cb)

# Líneas bajando a cada agente y cajas — Fila B
for (x, y, nom, sub, cf, cb) in grupos_B:
    ax.plot([x, x], [LINEA_Y, y + H/2 + 0.05], color='#AABCCC', linewidth=1.5, zorder=1)
    caja(ax, x, y, W, H, nom, sub, cf, cb)

# ─── FLUJOS FUNCIONALES (flechas punteadas) ───────────────────────────────────
arrow_kw = dict(arrowstyle='->', color='#AABCCC',
                lw=1.2, connectionstyle='arc3,rad=0.3')

# Marvin → Hal (investigación para RRHH)
ax.annotate('', xy=(2.0 + W/2 + 0.05, 9.2), xytext=(5.0 - W/2 - 0.05, 9.2),
            arrowprops=dict(arrowstyle='->', color='#88AACC', lw=1.2,
                            connectionstyle='arc3,rad=0.0'))
ax.text(3.5, 9.42, 'investiga para', ha='center', fontsize=6.5, color='#88AACC', style='italic')

# Asimov → Samantha
ax.annotate('', xy=(12.0 - W/2 - 0.05, 9.2), xytext=(8.5 + W/2 + 0.05, 9.2),
            arrowprops=dict(arrowstyle='->', color='#88AACC', lw=1.2,
                            connectionstyle='arc3,rad=0.0'))
ax.text(10.25, 9.42, 'alimenta', ha='center', fontsize=6.5, color='#88AACC', style='italic')

# Samantha → Lucy
ax.annotate('', xy=(16.5 - W/2 - 0.05, 9.2), xytext=(12.0 + W/2 + 0.05, 9.2),
            arrowprops=dict(arrowstyle='->', color='#88AACC', lw=1.2,
                            connectionstyle='arc3,rad=0.0'))
ax.text(14.25, 9.42, 'sustenta voz', ha='center', fontsize=6.5, color='#88AACC', style='italic')

# Asimov → Yarvis (diagonal)
ax.annotate('', xy=(2.0 + W/2, 6.5 + 0.15), xytext=(8.5 - 0.3, 9.2 - H/2 - 0.05),
            arrowprops=dict(arrowstyle='->', color='#88AACC', lw=1.0,
                            connectionstyle='arc3,rad=-0.2', linestyle='dashed'))

# ─── LEYENDA grupos funcionales ───────────────────────────────────────────────
leyenda_items = [
    (AZUL_MED,  'Operaciones internas (Hal, Marvin)'),
    (VERDE,     'Inteligencia y pensamiento (Asimov, Samantha)'),
    (VINO,      'Marca y comunicación (Lucy)'),
    (NARANJA,   'Crecimiento (Yarvis)'),
    ('#2E5A1A', 'Contenido y formatos (Spielberg, Jobs, Eva)'),
    (GRIS_OSC,  'Infraestructura (Wall-E)'),
]
for i, (color, label) in enumerate(leyenda_items):
    rx = 0.5
    ry = 4.8 - i * 0.55
    rect = FancyBboxPatch((rx, ry - 0.14), 0.35, 0.28,
                          boxstyle="round,pad=0.02", facecolor=color,
                          edgecolor='none', zorder=3)
    ax.add_patch(rect)
    ax.text(rx + 0.5, ry, label, va='center', fontsize=7.5, color=GRIS_OSC)

ax.text(0.5, 5.1, 'Áreas funcionales:', fontsize=8, fontweight='bold', color=AZUL_OSC)

# ─── PENDIENTES ───────────────────────────────────────────────────────────────
ax.text(10, 5.3, 'Pendientes de incorporar:', ha='center', fontsize=8,
        fontweight='bold', color=GRIS_MED)
pendientes = ['Clara', 'David', 'Agente Smith']
for i, nombre in enumerate(pendientes):
    px = 8.0 + i * 2.0
    rect = FancyBboxPatch((px - 0.8, 4.65), 1.6, 0.45,
                          boxstyle="round,pad=0.05", facecolor='#E8E8E8',
                          edgecolor='#AAAAAA', linewidth=1.5, linestyle='dashed', zorder=3)
    ax.add_patch(rect)
    ax.text(px, 4.87, nombre, ha='center', va='center', fontsize=8.5,
            color='#888888', style='italic', zorder=4)

OUT = '/Users/raulhermosillocarmona/Klebher/Equipo AI/organigrama-equipo-klebher.png'
plt.tight_layout(pad=0)
plt.savefig(OUT, dpi=180, bbox_inches='tight', facecolor='#F7F9FC')
print(f'Organigrama guardado: {OUT}')
