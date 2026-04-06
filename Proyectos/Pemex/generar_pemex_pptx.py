"""
JOBS — Presentation Designer & Business Storytelling Specialist
Equipo Klebher / Discursa

Generador de deck ejecutivo: Gestión de Crisis Reputacional PEMEX
20 láminas | Formato corporativo Discursa
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Cm
from pptx.oxml.ns import qn
from pptx.oxml import parse_xml
from lxml import etree
import copy

# ─── PALETA ───────────────────────────────────────────────────────────────────
AZUL      = RGBColor(0x09, 0x2A, 0x4A)   # #092A4A Discursa navy
ROJO      = RGBColor(0xCE, 0x11, 0x26)   # #CE1126 PEMEX red
BLANCO    = RGBColor(0xFF, 0xFF, 0xFF)
GRIS_OSC  = RGBColor(0x1A, 0x1A, 0x1A)
GRIS_MED  = RGBColor(0x4A, 0x4A, 0x4A)
GRIS_CLR  = RGBColor(0xF2, 0xF4, 0xF7)
AZUL_MED  = RGBColor(0x1A, 0x4A, 0x8A)

# ─── TIPOGRAFÍA ───────────────────────────────────────────────────────────────
FONT_T = "Calibri"   # Títulos
FONT_B = "Calibri"   # Cuerpo

# ─── DIMENSIONES (Widescreen 16:9) ────────────────────────────────────────────
W = Inches(13.33)
H = Inches(7.5)

# ─── HELPERS ──────────────────────────────────────────────────────────────────

def add_rect(slide, x, y, w, h, fill_rgb, line=False, line_rgb=None):
    shape = slide.shapes.add_shape(1, x, y, w, h)  # MSO_SHAPE_TYPE.RECTANGLE
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_rgb
    if line and line_rgb:
        shape.line.color.rgb = line_rgb
        shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    return shape

def add_textbox(slide, text, x, y, w, h,
                font_name=FONT_B, font_size=12, bold=False, italic=False,
                color=GRIS_OSC, align=PP_ALIGN.LEFT, wrap=True):
    txb = slide.shapes.add_textbox(x, y, w, h)
    txb.text_frame.word_wrap = wrap
    p = txb.text_frame.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.name = font_name
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return txb

def add_multiline(slide, lines, x, y, w, h,
                  font_name=FONT_B, font_size=10.5, color=GRIS_OSC,
                  bullet=True, line_spacing=None):
    """Agrega un textbox con múltiples líneas / bullets."""
    from pptx.util import Pt as sPt
    txb = slide.shapes.add_textbox(x, y, w, h)
    tf = txb.text_frame
    tf.word_wrap = True
    first = True
    for line in lines:
        if first:
            p = tf.paragraphs[0]
            first = False
        else:
            p = tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        if line_spacing:
            p.space_before = sPt(line_spacing)
        if bullet and line.strip():
            p.level = 0
        run = p.add_run()
        # Detectar negrita: **texto**
        if line.startswith("**") and line.endswith("**"):
            run.text = line[2:-2]
            run.font.bold = True
            run.font.color.rgb = AZUL
        elif line.startswith("• ") or line.startswith("- "):
            run.text = "  " + line[2:]
            run.font.color.rgb = color
        else:
            run.text = line
            run.font.color.rgb = color
        run.font.name = font_name
        run.font.size = sPt(font_size)
    return txb

def header_bar(slide, title_text, numero=None):
    """Banda superior azul con número y título."""
    bar = add_rect(slide, 0, 0, W, Inches(1.1), AZUL)
    # Número de lámina
    if numero:
        add_textbox(slide, str(numero).zfill(2),
                    Inches(0.3), Inches(0.15), Inches(0.6), Inches(0.8),
                    font_name=FONT_T, font_size=24, bold=True,
                    color=ROJO, align=PP_ALIGN.CENTER)
    # Línea vertical separadora
    sep = add_rect(slide, Inches(0.95), Inches(0.2), Inches(0.04), Inches(0.7), ROJO)
    # Título
    add_textbox(slide, title_text.upper(),
                Inches(1.1), Inches(0.2), Inches(11.5), Inches(0.75),
                font_name=FONT_T, font_size=16, bold=True,
                color=BLANCO, align=PP_ALIGN.LEFT)

def headline(slide, text):
    """Headline en azul oscuro bajo el header."""
    add_textbox(slide, text,
                Inches(0.5), Inches(1.25), Inches(12.3), Inches(0.85),
                font_name=FONT_T, font_size=13, bold=True, italic=True,
                color=AZUL, align=PP_ALIGN.LEFT)

def footer_bar(slide, firm="Discursa · Comunicación Estratégica Aumentada con IA", date="Marzo 2026"):
    bar = add_rect(slide, 0, H - Inches(0.38), W, Inches(0.38), AZUL)
    add_textbox(slide, firm,
                Inches(0.4), H - Inches(0.35), Inches(8), Inches(0.3),
                font_name=FONT_B, font_size=7.5, color=BLANCO, align=PP_ALIGN.LEFT)
    add_textbox(slide, date,
                Inches(11.5), H - Inches(0.35), Inches(1.6), Inches(0.3),
                font_name=FONT_B, font_size=7.5, color=BLANCO, align=PP_ALIGN.RIGHT)

def accent_line(slide, y=Inches(2.12)):
    """Línea roja delgada de acento bajo el headline."""
    add_rect(slide, Inches(0.5), y, Inches(12.33), Inches(0.03), ROJO)

def nota(slide, text):
    """Nota de presentador en gris claro al pie."""
    add_textbox(slide, f"Nota del presentador: {text}",
                Inches(0.5), H - Inches(0.75), Inches(12.3), Inches(0.35),
                font_name=FONT_B, font_size=7.5, italic=True,
                color=RGBColor(0x88, 0x88, 0x88))

def frase_cierre(slide, text):
    """Frase de cierre en cursiva azul medio."""
    add_textbox(slide, f'"{text}"',
                Inches(0.5), H - Inches(1.15), Inches(12.3), Inches(0.38),
                font_name=FONT_T, font_size=9.5, italic=True,
                color=AZUL_MED, align=PP_ALIGN.LEFT)

def bloque_color(slide, x, y, w, h, titulo, lineas, bg=AZUL, fg=BLANCO, font_size=9.5):
    """Caja de color con título y líneas."""
    add_rect(slide, x, y, w, h, bg)
    add_textbox(slide, titulo,
                x + Inches(0.1), y + Inches(0.07), w - Inches(0.2), Inches(0.3),
                font_name=FONT_T, font_size=10, bold=True, color=fg)
    ty = y + Inches(0.38)
    for linea in lineas:
        add_textbox(slide, f"→  {linea}",
                    x + Inches(0.12), ty, w - Inches(0.25), Inches(0.3),
                    font_name=FONT_B, font_size=font_size, color=fg)
        ty += Inches(0.28)

# ─── SLIDE FACTORY ────────────────────────────────────────────────────────────

def blank(prs):
    """Slide en blanco."""
    layout = prs.slide_layouts[6]  # blank
    slide = prs.slides.add_slide(layout)
    # Fondo blanco explícito
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = BLANCO
    return slide

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 1 — PORTADA
# ══════════════════════════════════════════════════════════════════════════════
def slide_01(prs):
    slide = blank(prs)
    # Fondo azul oscuro completo
    add_rect(slide, 0, 0, W, H, AZUL)
    # Banda roja inferior
    add_rect(slide, 0, H - Inches(1.6), W, Inches(1.6), ROJO)
    # Línea divisoria delgada blanca
    add_rect(slide, 0, H - Inches(1.65), W, Inches(0.05), BLANCO)

    # Logo / nombre firma
    add_textbox(slide, "DISCURSA",
                Inches(0.7), Inches(0.5), Inches(6), Inches(0.7),
                font_name=FONT_T, font_size=22, bold=True, color=BLANCO)
    add_textbox(slide, "Comunicación Estratégica Aumentada con Inteligencia Artificial",
                Inches(0.7), Inches(1.15), Inches(9), Inches(0.4),
                font_name=FONT_B, font_size=10, italic=True,
                color=RGBColor(0xCC, 0xCC, 0xFF))

    # Título principal
    add_textbox(slide, "GESTIÓN DE CRISIS\nREPUTACIONAL PARA PEMEX",
                Inches(0.7), Inches(2.0), Inches(10), Inches(2.0),
                font_name=FONT_T, font_size=36, bold=True, color=BLANCO)

    # Subtítulo
    add_textbox(slide,
                "Diagnóstico reputacional, matriz de crisis\ny propuesta de intervención estratégica",
                Inches(0.7), Inches(4.05), Inches(9), Inches(0.9),
                font_name=FONT_B, font_size=14, italic=True,
                color=RGBColor(0xCC, 0xDD, 0xFF))

    # Banda inferior
    add_textbox(slide, "DOCUMENTO CONFIDENCIAL  |  PROPUESTA COMERCIAL  |  MARZO 2026",
                Inches(0.7), H - Inches(1.3), Inches(11), Inches(0.5),
                font_name=FONT_B, font_size=10, bold=True, color=BLANCO)
    add_textbox(slide,
                "La crisis de imagen de Pemex ya no es un problema solo comunicacional:\n"
                "es una crisis de confianza con impacto operativo, político y financiero.",
                Inches(0.7), H - Inches(0.9), Inches(11.5), Inches(0.65),
                font_name=FONT_B, font_size=9, italic=True,
                color=RGBColor(0xFF, 0xDD, 0xDD))

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 2 — RESUMEN EJECUTIVO
# ══════════════════════════════════════════════════════════════════════════════
def slide_02(prs):
    slide = blank(prs)
    header_bar(slide, "Tesis Ejecutiva", 2)
    headline(slide, "Pemex enfrenta una erosión reputacional multidimensional; la respuesta viable es una intervención por fases.")
    accent_line(slide)
    footer_bar(slide)

    puntos = [
        "La reputación está siendo presionada por señales simultáneas: deuda, ejecución operativa, seguridad industrial, ambiente, proveedores y gobernanza.",
        "El deterioro reputacional no se corrige con mensajes aislados; requiere disciplina operativa, narrativa creíble y capacidad de respuesta en crisis.",
        "Proponemos un proyecto en fases: diagnóstico + arquitectura de crisis + implementación priorizada + acompañamiento.",
        "El resultado esperado: reducir volatilidad reputacional, mejorar consistencia institucional y elevar capacidad de contención ante incidentes.",
    ]
    add_multiline(slide, puntos, Inches(0.5), Inches(2.25), Inches(7.8), Inches(3.5),
                  font_size=11.5, bullet=True, line_spacing=4)

    # Diagrama de flujo simplificado
    etapas = ["Presión\nreputacional", "Riesgo\nde crisis", "Intervención\nDiscursa", "Estabilización"]
    colores = [ROJO, RGBColor(0xE0,0x60,0x10), AZUL_MED, RGBColor(0x1A,0x7A,0x3C)]
    for i, (etapa, col) in enumerate(zip(etapas, colores)):
        bx = Inches(8.7) + i * Inches(1.1)
        add_rect(slide, bx, Inches(2.4), Inches(0.95), Inches(0.95), col)
        add_textbox(slide, etapa, bx, Inches(2.4), Inches(0.95), Inches(0.95),
                    font_size=8.5, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)
        if i < 3:
            add_textbox(slide, "→", bx + Inches(0.97), Inches(2.75), Inches(0.12), Inches(0.3),
                        font_size=12, bold=True, color=AZUL)

    frase_cierre(slide, "No estamos proponiendo maquillaje narrativo; estamos proponiendo una estructura para gestionar una reputación bajo estrés.")

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 3 — CONTEXTO Y MOMENTO
# ══════════════════════════════════════════════════════════════════════════════
def slide_03(prs):
    slide = blank(prs)
    header_bar(slide, "Por qué Pemex entra en una zona de alta sensibilidad reputacional", 3)
    headline(slide, "La presión reputacional se intensifica cuando la narrativa oficial de rescate convive con señales persistentes de vulnerabilidad.")
    accent_line(slide)
    footer_bar(slide)

    # Tres hechos verificables
    hechos = [
        ("Form 20-F 2024", "Deuda financiera de US$97.6 mil millones al cierre de 2024.\n45.4% con vencimiento en los siguientes tres años."),
        ("Reuters, feb 2026", "Pemex reportó deuda financiera de US$84.5 mil millones al cierre de 2025.\nLa reducción no elimina la percepción de fragilidad."),
        ("Plan Estratégico 2025–2035", "El Gobierno de México sostiene una narrativa de rescate y soberanía energética.\nLa promesa política y la experiencia observable aún no se alinean."),
    ]
    bx = Inches(0.5)
    for titulo, contenido in hechos:
        add_rect(slide, bx, Inches(2.3), Inches(3.9), Inches(2.5), GRIS_CLR)
        add_rect(slide, bx, Inches(2.3), Inches(3.9), Inches(0.12), ROJO)
        add_textbox(slide, titulo, bx + Inches(0.2), Inches(2.38), Inches(3.5), Inches(0.38),
                    font_size=10.5, bold=True, color=AZUL)
        add_multiline(slide, contenido.split("\n"),
                      bx + Inches(0.2), Inches(2.8), Inches(3.6), Inches(1.9),
                      font_size=10, bullet=False)
        bx += Inches(4.1)

    # Interpretación estratégica
    add_rect(slide, Inches(0.5), Inches(5.0), Inches(12.3), Inches(0.7), AZUL)
    add_textbox(slide,
                "Interpretación estratégica: la reputación se desgasta cuando la promesa política y la experiencia "
                "observable de los públicos no se alinean del todo.",
                Inches(0.65), Inches(5.05), Inches(12.0), Inches(0.6),
                font_size=10.5, italic=True, color=BLANCO)
    frase_cierre(slide, "El punto no es negar los avances; es advertir que la conversación pública todavía percibe más riesgo que recuperación.")

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 4 — DIAGNÓSTICO MULTIDIMENSIONAL
# ══════════════════════════════════════════════════════════════════════════════
def slide_04(prs):
    slide = blank(prs)
    header_bar(slide, "La crisis reputacional de Pemex es multidimensional", 4)
    headline(slide, "La erosión reputacional proviene de la convergencia de seis dimensiones que se retroalimentan.")
    accent_line(slide)
    footer_bar(slide)

    dimensiones = [
        ("Financiera",        "Deuda, vencimientos,\ndependencia del apoyo soberano."),
        ("Operativa",         "Producción, refinación,\nmantenimiento, proveedores."),
        ("Seguridad Industrial","Accidentes, riesgos acumulados,\nprotocolos de respuesta."),
        ("Ambiental / ESG",   "Derrames, emisiones,\nlicencias sociales, escrutinio ESG."),
        ("Gobernanza",        "Transparencia, ejecución,\ninterferencia política percibida."),
        ("Narrativa Pública", "Cobertura mediática,\ndisputa ideológica del relato."),
    ]
    # Dos filas de 3
    for i, (titulo, desc) in enumerate(dimensiones):
        col = i % 3
        row = i // 3
        bx = Inches(0.5) + col * Inches(4.28)
        by = Inches(2.35) + row * Inches(1.6)
        add_rect(slide, bx, by, Inches(4.1), Inches(1.45),
                 AZUL if i % 2 == 0 else AZUL_MED)
        add_textbox(slide, titulo, bx + Inches(0.15), by + Inches(0.1), Inches(3.8), Inches(0.38),
                    font_size=11, bold=True, color=BLANCO)
        add_rect(slide, bx + Inches(0.15), by + Inches(0.5), Inches(0.5), Inches(0.03), ROJO)
        add_multiline(slide, desc.split("\n"),
                      bx + Inches(0.15), by + Inches(0.6), Inches(3.8), Inches(0.75),
                      font_size=9.5, bullet=False, color=RGBColor(0xCC, 0xDD, 0xFF))

    # Centro: etiqueta
    add_rect(slide, Inches(5.6), Inches(3.3), Inches(2.1), Inches(0.65), ROJO)
    add_textbox(slide, "CRISIS DE\nCONFIANZA", Inches(5.65), Inches(3.32), Inches(2.0), Inches(0.6),
                font_size=10, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)
    frase_cierre(slide, "Cuando la crisis es multidimensional, la respuesta también debe serlo.")

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 5 — SEÑALES DE DETERIORO
# ══════════════════════════════════════════════════════════════════════════════
def slide_05(prs):
    slide = blank(prs)
    header_bar(slide, "Señales que alimentan el deterioro reputacional", 5)
    headline(slide, "La reputación se daña cuando distintos públicos reciben, una y otra vez, señales de riesgo, retraso u opacidad.")
    accent_line(slide)
    footer_bar(slide)

    stakeholders = [
        ("Mercados e inversionistas", "Dependencia del soberano y dudas sobre ejecución del plan estratégico."),
        ("Proveedores",               "Tensión de liquidez y desgaste de la relación contractual."),
        ("Opinión pública",           "Asociación con accidentes, pérdidas, ineficiencia o conflictividad."),
        ("Stakeholders técnicos",     "Preocupación por mantenimiento, seguridad y disciplina operativa."),
        ("Entorno ESG",               "Cuestionamientos sobre transparencia, sostenibilidad y control ambiental."),
        ("Sistema político / medios", "Pemex como símbolo de soberanía, carga fiscal o mala gestión según el actor."),
    ]
    for i, (actor, señal) in enumerate(stakeholders):
        by = Inches(2.3) + i * Inches(0.72)
        # Barra izquierda de color
        color = ROJO if i % 2 == 0 else AZUL_MED
        add_rect(slide, Inches(0.5), by, Inches(0.1), Inches(0.58), color)
        add_textbox(slide, actor,
                    Inches(0.7), by + Inches(0.04), Inches(3.2), Inches(0.3),
                    font_size=10.5, bold=True, color=AZUL)
        add_textbox(slide, señal,
                    Inches(3.95), by + Inches(0.04), Inches(9.0), Inches(0.5),
                    font_size=10, color=GRIS_OSC)
        # Línea divisoria
        add_rect(slide, Inches(0.5), by + Inches(0.61), Inches(12.3), Inches(0.015),
                 RGBColor(0xDD, 0xDD, 0xDD))

    frase_cierre(slide, "La reputación no cae por un solo evento; cae por acumulación de señales que distintos públicos interpretan como patrón.")

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 6 — STAKEHOLDERS
# ══════════════════════════════════════════════════════════════════════════════
def slide_06(prs):
    slide = blank(prs)
    header_bar(slide, "Mapa de Stakeholders y Frentes de Presión", 6)
    headline(slide, "La gestión reputacional de Pemex exige ordenar públicos por capacidad de daño, amplificación y necesidad de contención.")
    accent_line(slide)
    footer_bar(slide)

    # Cuadrante: Influencia (Y) vs Riesgo reputacional (X)
    # Área del cuadrante
    add_rect(slide, Inches(0.5), Inches(2.3), Inches(8.5), Inches(3.8), GRIS_CLR)
    # Ejes
    add_rect(slide, Inches(0.5), Inches(4.2), Inches(8.5), Inches(0.03), AZUL)
    add_rect(slide, Inches(4.75), Inches(2.3), Inches(0.03), Inches(3.8), AZUL)
    # Etiquetas ejes
    add_textbox(slide, "← Menor riesgo reputacional    Mayor riesgo reputacional →",
                Inches(0.5), Inches(6.15), Inches(8.5), Inches(0.3),
                font_size=8, italic=True, color=GRIS_MED, align=PP_ALIGN.CENTER)
    add_textbox(slide, "Mayor\ninfl.", Inches(0.05), Inches(2.3), Inches(0.4), Inches(0.7),
                font_size=7.5, color=GRIS_MED, align=PP_ALIGN.CENTER)
    add_textbox(slide, "Menor\ninfl.", Inches(0.05), Inches(5.6), Inches(0.4), Inches(0.6),
                font_size=7.5, color=GRIS_MED, align=PP_ALIGN.CENTER)

    # Stakeholders en cuadrante
    actores_pos = [
        ("Gobierno federal",      Inches(0.7),  Inches(2.5),  AZUL),
        ("Medios / OL",           Inches(5.3),  Inches(2.5),  ROJO),
        ("Calificadoras",         Inches(5.3),  Inches(3.2),  ROJO),
        ("Trabajadores",          Inches(0.7),  Inches(4.4),  AZUL_MED),
        ("Proveedores",           Inches(5.3),  Inches(4.4),  RGBColor(0xCC,0x66,0x00)),
        ("Comunidades",           Inches(2.5),  Inches(5.3),  AZUL_MED),
        ("Org. ambientales",      Inches(5.3),  Inches(5.3),  ROJO),
        ("Alta dirección",        Inches(2.5),  Inches(2.5),  AZUL),
    ]
    for nombre, bx, by, col in actores_pos:
        add_rect(slide, bx, by, Inches(1.8), Inches(0.45), col)
        add_textbox(slide, nombre, bx + Inches(0.05), by + Inches(0.07),
                    Inches(1.7), Inches(0.32),
                    font_size=8.5, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)

    # Leyenda
    leyenda = [
        (ROJO,    "Contener / alta prioridad"),
        (AZUL,    "Alinear / mantener"),
        (AZUL_MED,"Informar / monitorear"),
        (RGBColor(0xCC,0x66,0x00), "Persuadir / reparar"),
    ]
    ly = Inches(2.5)
    add_textbox(slide, "ACCIÓN RECOMENDADA",
                Inches(9.3), Inches(2.3), Inches(3.7), Inches(0.35),
                font_size=9, bold=True, color=AZUL)
    for col, texto in leyenda:
        add_rect(slide, Inches(9.3), ly, Inches(0.25), Inches(0.25), col)
        add_textbox(slide, texto, Inches(9.65), ly, Inches(3.4), Inches(0.28),
                    font_size=9.5, color=GRIS_OSC)
        ly += Inches(0.42)

    frase_cierre(slide, "Una crisis bien gestionada reconoce que cada público escucha distinto.")

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 7 — NARRATIVAS EN DISPUTA
# ══════════════════════════════════════════════════════════════════════════════
def slide_07(prs):
    slide = blank(prs)
    header_bar(slide, "Narrativas Dominantes sobre Pemex", 7)
    headline(slide, "La conversación pública está atravesada por una disputa entre narrativa soberanista, de inviabilidad y técnica de ejecución.")
    accent_line(slide)
    footer_bar(slide)

    narrativas = [
        ("N1\nRescate\nSoberano",    "Pemex como activo nacional, palanca energética y emblema del Estado.",   AZUL),
        ("N2\nFragilidad\nEstructural","Pemex como pasivo fiscal, operativo y reputacional.",                  ROJO),
        ("N3\nPresión\nOperativa",   "Lectura técnica: mantenimiento, refinación, deuda y productividad.",     AZUL_MED),
        ("N4\nRiesgo ESG\nGobernanza","Seguridad, ambiente, transparencia y control institucional.",           RGBColor(0x8B,0x00,0x00)),
        ("N5\nOportunidad\nde Cambio","Posibilidad de reposicionar si la comunicación acompaña correctores.",  RGBColor(0x1A,0x7A,0x3C)),
    ]
    for i, (cod, desc, col) in enumerate(narrativas):
        bx = Inches(0.5) + i * Inches(2.5)
        add_rect(slide, bx, Inches(2.35), Inches(2.3), Inches(4.0), col)
        add_textbox(slide, cod, bx + Inches(0.1), Inches(2.45), Inches(2.1), Inches(0.85),
                    font_size=10.5, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)
        add_rect(slide, bx + Inches(0.1), Inches(3.35), Inches(2.1), Inches(0.03), BLANCO)
        add_multiline(slide, [desc],
                      bx + Inches(0.1), Inches(3.45), Inches(2.1), Inches(2.7),
                      font_size=9.5, bullet=False,
                      color=RGBColor(0xFF,0xFF,0xFF))

    frase_cierre(slide, "El error no es tener una narrativa; el error es sostener una narrativa que los hechos contradicen.")

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 8 — MATRIZ DE CRISIS
# ══════════════════════════════════════════════════════════════════════════════
def slide_08(prs):
    slide = blank(prs)
    header_bar(slide, "Matriz de Crisis: Gravedad × Probabilidad × Impacto Reputacional", 8)
    headline(slide, "Los riesgos más sensibles combinan alta probabilidad, alta capacidad de amplificación y alto daño a la confianza.")
    accent_line(slide)
    footer_bar(slide)

    # Matriz 3x3
    mx, my = Inches(0.5), Inches(2.35)
    cw, ch = Inches(2.7), Inches(1.1)
    colores_m = [
        [RGBColor(0x1A,0x7A,0x3C), RGBColor(0xCC,0x88,0x00), ROJO],
        [RGBColor(0x1A,0x7A,0x3C), RGBColor(0xCC,0x88,0x00), ROJO],
        [RGBColor(0x1A,0x7A,0x3C), RGBColor(0x1A,0x7A,0x3C), RGBColor(0xCC,0x88,0x00)],
    ]
    labs_col = ["Baja probabilidad", "Media probabilidad", "Alta probabilidad"]
    labs_row = ["Alto impacto", "Medio impacto", "Bajo impacto"]
    # Headers
    for j, lab in enumerate(labs_col):
        add_textbox(slide, lab, mx + j * cw, Inches(2.1), cw, Inches(0.22),
                    font_size=8, bold=True, color=AZUL, align=PP_ALIGN.CENTER)
    for i, lab in enumerate(labs_row):
        add_textbox(slide, lab, Inches(0.02), my + i * ch, Inches(0.47), ch,
                    font_size=7.5, bold=True, color=AZUL, align=PP_ALIGN.CENTER)
    for i in range(3):
        for j in range(3):
            add_rect(slide, mx + j * cw + Inches(0.04), my + i * ch + Inches(0.04),
                     cw - Inches(0.08), ch - Inches(0.08), colores_m[i][j])

    # Riesgos en zona roja (alto impacto + alta probabilidad)
    riesgos_rojos = [
        "Accidente mayor con víctimas\no afectación ambiental",
        "Escalada pública por mantenimiento\ninsuficiente o fallas operativas",
        "Conflicto con proveedores que\nafecte continuidad operativa",
        "Rebaja reputacional ligada a\ngobernanza o liquidez",
    ]
    add_textbox(slide, "ZONA ROJA — Intervención inmediata",
                Inches(8.7), Inches(2.3), Inches(4.5), Inches(0.35),
                font_size=10, bold=True, color=ROJO)
    for i, r in enumerate(riesgos_rojos):
        add_rect(slide, Inches(8.7), Inches(2.7) + i * Inches(0.72), Inches(0.1), Inches(0.55), ROJO)
        add_textbox(slide, r, Inches(8.9), Inches(2.7) + i * Inches(0.72), Inches(4.2), Inches(0.55),
                    font_size=9.5, color=GRIS_OSC)

    # Riesgo ámbar
    add_textbox(slide, "ZONA ÁMBAR — Monitoreo activo",
                Inches(8.7), Inches(5.7), Inches(4.5), Inches(0.3),
                font_size=9.5, bold=True, color=RGBColor(0xCC,0x88,0x00))
    ambar = ["Conflicto laboral con tracción mediática",
             "Narrativa de opacidad en indicadores",
             "Presión digital por incidentes recurrentes"]
    for i, r in enumerate(ambar):
        add_textbox(slide, f"• {r}", Inches(8.9), Inches(6.05) + i * Inches(0.28),
                    Inches(4.2), Inches(0.26), font_size=9, color=GRIS_OSC)

    frase_cierre(slide, "La matriz ordena una regla práctica: intervenir primero donde un evento técnico puede convertirse, en horas, en una crisis narrativa.")

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 9 — BRECHAS DE COMUNICACIÓN
# ══════════════════════════════════════════════════════════════════════════════
def slide_09(prs):
    slide = blank(prs)
    header_bar(slide, "Brechas de Comunicación Institucional que Agravan el Riesgo", 9)
    headline(slide, "El problema no es solo qué se dice; es cuándo, con qué evidencia, quién lo dice y si la operación respalda el mensaje.")
    accent_line(slide)
    footer_bar(slide)

    brechas = [
        ("Velocidad",     "Reacción desigual frente a incidentes sensibles.",                           ROJO),
        ("Consistencia",  "Mensajes institucionales, políticos y operativos no siempre convergen.",     ROJO),
        ("Evidencia",     "Escasez de prueba visible sobre correctores, avances o aprendizaje.",        ROJO),
        ("Empatía",       "Riesgos de lenguaje defensivo, tecnocrático o deshumanizado en crisis.",     RGBColor(0xCC,0x88,0x00)),
        ("Segmentación",  "Falta de mensajes diferenciados por tipo de stakeholder.",                   RGBColor(0xCC,0x88,0x00)),
        ("Monitoreo",     "Oportunidad para robustecer escucha temprana y sistema de alertamiento.",    AZUL_MED),
    ]
    for i, (nombre, desc, col) in enumerate(brechas):
        row = i // 2
        c   = i % 2
        bx = Inches(0.5) + c * Inches(6.4)
        by = Inches(2.3) + row * Inches(1.2)
        add_rect(slide, bx, by, Inches(6.0), Inches(1.05), GRIS_CLR)
        add_rect(slide, bx, by, Inches(0.15), Inches(1.05), col)
        add_textbox(slide, f"BRECHA DE {nombre.upper()}",
                    bx + Inches(0.25), by + Inches(0.1), Inches(5.6), Inches(0.32),
                    font_size=10, bold=True, color=AZUL)
        add_textbox(slide, desc,
                    bx + Inches(0.25), by + Inches(0.5), Inches(5.6), Inches(0.5),
                    font_size=9.5, color=GRIS_OSC)

    frase_cierre(slide, "Sin corrección de estas brechas, incluso una buena noticia corre el riesgo de ser leída con escepticismo.")

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 10 — CASOS COMPARABLES
# ══════════════════════════════════════════════════════════════════════════════
def slide_10(prs):
    slide = blank(prs)
    header_bar(slide, "Qué Enseñan los Casos Comparables del Sector Energético", 10)
    headline(slide, "Los casos útiles no son campañas; son combinaciones de gobernanza, transparencia, disciplina operativa y vocería alineada.")
    accent_line(slide)
    footer_bar(slide)

    casos = [
        ("PETROBRAS",  "Brasil", "Caso de referencia",
         ["Compliance con tres pilares: prevención,\ndetección y remediación.",
          "Transparencia radical en reportes anuales\ny de sostenibilidad.",
          "Regreso a foros de integridad internacionales."],
         RGBColor(0x1A,0x7A,0x3C)),
        ("EQUINOR",    "Noruega", "Modelo de reposicionamiento",
         ["Cambio de nombre de Statoil → Equinor en 2018.",
          "Respaldado con inversión real del 15-20%\nde capex en energías renovables.",
          "Coherencia entre narrativa, portafolio\ny señal estratégica."],
         AZUL_MED),
        ("BP",         "Reino Unido", "Anti-modelo",
         ["CEO minimizó el impacto de Deepwater Horizon.",
          "Incoherencia entre discurso de sostenibilidad\ny realidad operativa.",
          "La reputación nunca se recuperó completamente."],
         ROJO),
    ]
    for i, (empresa, pais, rol, puntos, col) in enumerate(casos):
        bx = Inches(0.5) + i * Inches(4.28)
        # Header del caso
        add_rect(slide, bx, Inches(2.35), Inches(4.1), Inches(0.75), col)
        add_textbox(slide, empresa, bx + Inches(0.15), Inches(2.4), Inches(2.5), Inches(0.4),
                    font_size=14, bold=True, color=BLANCO)
        add_textbox(slide, f"{pais} · {rol}", bx + Inches(0.15), Inches(2.78),
                    Inches(3.8), Inches(0.28), font_size=8.5, italic=True, color=BLANCO)
        # Cuerpo
        add_rect(slide, bx, Inches(3.12), Inches(4.1), Inches(2.9),
                 RGBColor(0xF8,0xF9,0xFA))
        add_rect(slide, bx, Inches(3.12), Inches(0.08), Inches(2.9), col)
        for j, pt in enumerate(puntos):
            add_multiline(slide, [f"→  {pt}"],
                          bx + Inches(0.2), Inches(3.2) + j * Inches(0.92),
                          Inches(3.7), Inches(0.85), font_size=9.5, bullet=False)

    # Lección transversal
    add_rect(slide, Inches(0.5), Inches(6.1), Inches(12.3), Inches(0.52), AZUL)
    add_textbox(slide, "Lección transversal: la reputación se recupera cuando el mensaje se vuelve verificable.",
                Inches(0.65), Inches(6.16), Inches(12.0), Inches(0.38),
                font_size=10.5, italic=True, color=BLANCO)
    footer_bar(slide)

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 11 — VENTANA DE OPORTUNIDAD
# ══════════════════════════════════════════════════════════════════════════════
def slide_11(prs):
    slide = blank(prs)
    header_bar(slide, "Por qué este es un Momento Útil para Intervenir", 11)
    headline(slide, "Todavía existe una ventana de oportunidad para ordenar narrativa, protocolos y relación con stakeholders antes del próximo evento detonante.")
    accent_line(slide)
    footer_bar(slide)

    # Diagrama de ventana
    add_rect(slide, Inches(0.5), Inches(2.4), Inches(5.0), Inches(3.5), GRIS_CLR)
    add_textbox(slide, "DETERIORO\nACUMULADO",
                Inches(0.7), Inches(2.55), Inches(2.0), Inches(0.7),
                font_size=11, bold=True, color=ROJO, align=PP_ALIGN.CENTER)
    # Flecha
    add_textbox(slide, "→  VENTANA →",
                Inches(2.75), Inches(3.85), Inches(1.2), Inches(0.45),
                font_size=13, bold=True, color=RGBColor(0xCC,0x88,0x00), align=PP_ALIGN.CENTER)
    add_textbox(slide, "CAPACIDAD DE\nCORRECCIÓN",
                Inches(3.8), Inches(2.55), Inches(1.5), Inches(0.7),
                font_size=11, bold=True, color=RGBColor(0x1A,0x7A,0x3C), align=PP_ALIGN.CENTER)

    puntos = [
        "Existe espacio para pasar de comunicación reactiva a una arquitectura de prevención y respuesta.",
        "La narrativa oficial de reordenamiento energético ofrece una plataforma aprovechable, siempre que se vuelva más creíble y demostrable.",
        "La experiencia comparada muestra que los periodos de presión son también los momentos en que más valor genera una consultoría bien enfocada.",
        "El proyecto puede iniciar por capas: primero orden, luego profundidad, después implementación completa.",
    ]
    add_multiline(slide, puntos, Inches(6.0), Inches(2.4), Inches(6.8), Inches(3.5),
                  font_size=11, bullet=True, line_spacing=6)
    frase_cierre(slide, "Todavía no es tarde para intervenir, pero sí es tarde para responder con improvisación.")

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 12 — OBJETIVO DEL PROYECTO
# ══════════════════════════════════════════════════════════════════════════════
def slide_12(prs):
    slide = blank(prs)
    header_bar(slide, "Objetivo General y Objetivos Específicos", 12)
    headline(slide, "Diseñar e implementar una arquitectura de gestión de crisis reputacional que permita a Pemex anticipar, contener y responder mejor.")
    accent_line(slide)
    footer_bar(slide)

    # Objetivo general
    add_rect(slide, Inches(0.5), Inches(2.35), Inches(12.3), Inches(1.0), AZUL)
    add_textbox(slide, "OBJETIVO GENERAL",
                Inches(0.65), Inches(2.42), Inches(3.0), Inches(0.3),
                font_size=9, bold=True, color=ROJO)
    add_textbox(slide,
                "Fortalecer la capacidad institucional para gestionar la crisis reputacional "
                "de manera preventiva, coordinada y creíble.",
                Inches(0.65), Inches(2.72), Inches(12.0), Inches(0.55),
                font_size=11.5, bold=True, color=BLANCO)

    # Objetivos específicos
    especificos = [
        ("01", "Ordenar el diagnóstico reputacional y priorizar riesgos críticos."),
        ("02", "Diseñar narrativa, mensajes y criterios de vocería por stakeholder."),
        ("03", "Construir protocolos de respuesta para incidentes de alto impacto."),
        ("04", "Mejorar coordinación entre comunicación, operación y toma de decisiones."),
        ("05", "Instalar mecanismos de monitoreo, alerta y evaluación continua."),
    ]
    for i, (num, desc) in enumerate(especificos):
        by = Inches(3.55) + i * Inches(0.58)
        add_rect(slide, Inches(0.5), by, Inches(0.55), Inches(0.48), ROJO)
        add_textbox(slide, num, Inches(0.5), by + Inches(0.08), Inches(0.55), Inches(0.3),
                    font_size=11, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)
        add_rect(slide, Inches(1.1), by, Inches(11.65), Inches(0.48), GRIS_CLR)
        add_textbox(slide, desc, Inches(1.2), by + Inches(0.1), Inches(11.4), Inches(0.35),
                    font_size=10.5, color=GRIS_OSC)

    frase_cierre(slide, "El proyecto no busca solo comunicar mejor; busca preparar mejor a la organización para escenarios de presión real.")

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 13 — MODELO DE INTERVENCIÓN
# ══════════════════════════════════════════════════════════════════════════════
def slide_13(prs):
    slide = blank(prs)
    header_bar(slide, "Modelo de Intervención Propuesto", 13)
    headline(slide, "La recomendación es trabajar en cuatro fases consecutivas y parcialmente superpuestas.")
    accent_line(slide)
    footer_bar(slide)

    fases = [
        ("FASE 1", "Diagnóstico y\nEscucha Estratégica",
         ["Análisis documental\ny mediático", "Entrevistas con\nstakeholders clave", "Mapeo de riesgos\ny narrativas"],
         "Semanas 1–4", AZUL),
        ("FASE 2", "Arquitectura\nde Crisis",
         ["Narrativa marco\ny mensajes", "Mapa de riesgo\npriorizado", "Criterios de\nvocería"],
         "Semanas 5–8", AZUL_MED),
        ("FASE 3", "Protocolos,\nManuales y Simulación",
         ["Manual de respuesta\na crisis", "Protocolos de\nactivación", "Simulacro de\nescenarios"],
         "Semanas 9–12", RGBColor(0x2A, 0x6A, 0x9A)),
        ("FASE 4", "Acompañamiento\ny Monitoreo",
         ["Tablero de alertas\ny seguimiento", "Comité quincenal\nde revisión", "Ajuste en\ntiempo real"],
         "Semanas 13–16", RGBColor(0x1A, 0x7A, 0x3C)),
    ]
    for i, (cod, titulo, items, plazo, col) in enumerate(fases):
        bx = Inches(0.5) + i * Inches(3.21)
        # Header
        add_rect(slide, bx, Inches(2.35), Inches(3.05), Inches(0.85), col)
        add_textbox(slide, cod, bx + Inches(0.1), Inches(2.42), Inches(1.0), Inches(0.3),
                    font_size=10, bold=True, color=ROJO)
        add_textbox(slide, titulo, bx + Inches(0.1), Inches(2.7), Inches(2.85), Inches(0.45),
                    font_size=10.5, bold=True, color=BLANCO)
        # Items
        add_rect(slide, bx, Inches(3.22), Inches(3.05), Inches(2.65), GRIS_CLR)
        for j, item in enumerate(items):
            add_rect(slide, bx + Inches(0.15), Inches(3.35) + j * Inches(0.85),
                     Inches(0.08), Inches(0.65), col)
            add_textbox(slide, item,
                        bx + Inches(0.32), Inches(3.38) + j * Inches(0.85),
                        Inches(2.6), Inches(0.6), font_size=9.5, color=GRIS_OSC)
        # Plazo
        add_rect(slide, bx, Inches(5.89), Inches(3.05), Inches(0.38), col)
        add_textbox(slide, plazo, bx + Inches(0.1), Inches(5.93), Inches(2.8), Inches(0.3),
                    font_size=9, bold=True, color=BLANCO)
        # Flecha entre fases
        if i < 3:
            add_textbox(slide, "→", bx + Inches(3.07), Inches(3.6), Inches(0.12), Inches(0.35),
                        font_size=14, bold=True, color=AZUL)

    # Entregable principal por fase
    add_textbox(slide,
                "Entregables: Diagnóstico ejecutivo  |  Narrativa + mensajes + vocería  |  Manual de crisis + simulacro  |  Tablero + acompañamiento",
                Inches(0.5), Inches(6.38), Inches(12.3), Inches(0.28),
                font_size=8.5, italic=True, color=AZUL, align=PP_ALIGN.CENTER)
    frase_cierre(slide, "La clave del diseño es pasar rápido del diagnóstico a herramientas accionables.")

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 14 — SERVICIOS OFRECIDOS
# ══════════════════════════════════════════════════════════════════════════════
def slide_14(prs):
    slide = blank(prs)
    header_bar(slide, "Servicios Incluidos en la Propuesta", 14)
    headline(slide, "La propuesta combina análisis, diseño estratégico, entrenamiento y acompañamiento de crisis.")
    accent_line(slide)
    footer_bar(slide)

    frentes = [
        ("FRENTE 1\nDiagnóstico\nReputacional",
         ["Análisis documental, mediático y de narrativas",
          "Mapa de stakeholders y percepciones críticas",
          "Priorización de riesgos reputacionales"], AZUL),
        ("FRENTE 2\nEstrategia de\nComunicación",
         ["Narrativa marco y mensajes maestros",
          "Árbol de mensajes por audiencia",
          "Criterios de vocería y posicionamiento"], AZUL_MED),
        ("FRENTE 3\nGestión Operativa\nde Crisis",
         ["Protocolos de activación y escalamiento",
          "Rutas de aprobación y comité de crisis",
          "Escenarios, FAQs y guiones de respuesta"], RGBColor(0x2A,0x6A,0x9A)),
        ("FRENTE 4\nFortalecimiento\nInstitucional",
         ["Media training / entrenamiento de vocería",
          "Simulacro de crisis con escenarios reales",
          "Monitoreo y ajuste durante implementación"], RGBColor(0x1A,0x7A,0x3C)),
    ]
    for i, (titulo, items, col) in enumerate(frentes):
        bx = Inches(0.5) + i * Inches(3.21)
        add_rect(slide, bx, Inches(2.35), Inches(3.05), Inches(4.3), GRIS_CLR)
        add_rect(slide, bx, Inches(2.35), Inches(3.05), Inches(0.12), col)
        add_textbox(slide, titulo, bx + Inches(0.2), Inches(2.42), Inches(2.75), Inches(0.95),
                    font_size=10.5, bold=True, color=AZUL)
        add_rect(slide, bx + Inches(0.2), Inches(3.4), Inches(2.65), Inches(0.03), col)
        for j, item in enumerate(items):
            add_textbox(slide, f"→  {item}",
                        bx + Inches(0.2), Inches(3.52) + j * Inches(0.85),
                        Inches(2.72), Inches(0.75), font_size=9.5, color=GRIS_OSC)
    frase_cierre(slide, "El valor no está en una sola pieza; está en la coherencia del sistema completo.")

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 15 — ENTREGABLES
# ══════════════════════════════════════════════════════════════════════════════
def slide_15(prs):
    slide = blank(prs)
    header_bar(slide, "Entregables por Fase", 15)
    headline(slide, "Cada fase deja productos utilizables por el cliente, no solo observaciones de consultoría.")
    accent_line(slide)
    footer_bar(slide)

    entregables = [
        ("Diagnóstico Reputacional Ejecutivo",    "Fase 1", "PDF + PPT",  AZUL),
        ("Matriz de Crisis Reputacional",          "Fase 1", "PPT + Word", AZUL),
        ("Mapa de Stakeholders y Focos de Presión","Fase 1", "PDF + PPT",  AZUL),
        ("Narrativa Estratégica y Mensajes Rectores","Fase 2","Word + PPT",AZUL_MED),
        ("Manual Básico de Respuesta a Crisis",    "Fase 3", "Word",       RGBColor(0x2A,0x6A,0x9A)),
        ("Protocolo de Vocería y Speaking Points", "Fase 3", "Word + PPT", RGBColor(0x2A,0x6A,0x9A)),
        ("Tablero de Monitoreo y Alertas",         "Fase 4", "Dashboard",  RGBColor(0x1A,0x7A,0x3C)),
        ("Sesión de Simulación / Media Training",  "Fase 3", "Presencial", RGBColor(0x2A,0x6A,0x9A)),
    ]
    # Encabezado de tabla
    cols_x = [Inches(0.5), Inches(7.8), Inches(10.3)]
    cols_w = [Inches(7.2), Inches(2.4), Inches(2.5)]
    heads  = ["Entregable", "Fase", "Formato"]
    for j, (hx, hw, h) in enumerate(zip(cols_x, cols_w, heads)):
        add_rect(slide, hx, Inches(2.35), hw, Inches(0.38), AZUL)
        add_textbox(slide, h, hx + Inches(0.1), Inches(2.4), hw - Inches(0.1), Inches(0.28),
                    font_size=9.5, bold=True, color=BLANCO)
    for i, (ent, fase, fmt, col) in enumerate(entregables):
        by = Inches(2.75) + i * Inches(0.46)
        bg = GRIS_CLR if i % 2 == 0 else BLANCO
        for j, (hx, hw) in enumerate(zip(cols_x, cols_w)):
            add_rect(slide, hx, by, hw, Inches(0.44), bg)
        add_rect(slide, cols_x[0], by, Inches(0.1), Inches(0.44), col)
        add_textbox(slide, ent, cols_x[0] + Inches(0.18), by + Inches(0.09),
                    cols_w[0] - Inches(0.2), Inches(0.28), font_size=9.5, color=GRIS_OSC)
        add_textbox(slide, fase, cols_x[1] + Inches(0.1), by + Inches(0.09),
                    cols_w[1] - Inches(0.15), Inches(0.28), font_size=9.5, bold=True, color=col)
        add_textbox(slide, fmt, cols_x[2] + Inches(0.1), by + Inches(0.09),
                    cols_w[2] - Inches(0.15), Inches(0.28), font_size=9.5, color=GRIS_MED)

    frase_cierre(slide, "Cada entregable está pensado para servir en la siguiente crisis, no solo para cerrar el proyecto.")

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 16 — CRONOGRAMA
# ══════════════════════════════════════════════════════════════════════════════
def slide_16(prs):
    slide = blank(prs)
    header_bar(slide, "Cronograma Sugerido de Ejecución", 16)
    headline(slide, "La intervención puede correrse en 12 a 16 semanas, con entregables desde las primeras cuatro semanas.")
    accent_line(slide)
    footer_bar(slide)

    bloques = [
        ("Semanas 1–4",  "Diagnóstico y\nEscucha",
         "Levantamiento, entrevistas, revisión documental,\nescucha mediática y digital.",
         AZUL, 0, 4),
        ("Semanas 5–8",  "Arquitectura\nde Crisis",
         "Diagnóstico ejecutivo, matriz de crisis,\nmapa de stakeholders, narrativa y mensajes.",
         AZUL_MED, 4, 4),
        ("Semanas 9–12", "Protocolos\ny Simulación",
         "Manual de respuesta, protocolos, rutas de\naprobación, entrenamiento y simulacro.",
         RGBColor(0x2A,0x6A,0x9A), 8, 4),
        ("Semanas 13–16","Acompañamiento\ne Implementación",
         "Ajuste final, tablero de seguimiento,\ncomité de crisis y acompañamiento inicial.",
         RGBColor(0x1A,0x7A,0x3C), 12, 4),
    ]
    # Barra de semanas (1-16)
    bar_x = Inches(2.3)
    bar_y = Inches(2.5)
    bar_w = Inches(10.5)
    sem_w = bar_w / 16
    for s in range(16):
        bg = RGBColor(0xE8,0xEE,0xF4) if s % 2 == 0 else BLANCO
        add_rect(slide, bar_x + s * sem_w, bar_y, sem_w, Inches(0.3), bg)
        add_textbox(slide, str(s+1),
                    bar_x + s * sem_w, bar_y + Inches(0.04), sem_w, Inches(0.22),
                    font_size=7, color=GRIS_MED, align=PP_ALIGN.CENTER)

    for i, (label, titulo, desc, col, inicio, dur) in enumerate(bloques):
        by = Inches(2.98) + i * Inches(1.02)
        # Etiqueta
        add_textbox(slide, label, Inches(0.1), by + Inches(0.15), Inches(2.1), Inches(0.3),
                    font_size=8.5, bold=True, color=col)
        # Barra Gantt
        bx = bar_x + inicio * sem_w
        bw = dur * sem_w
        add_rect(slide, bx, by, bw, Inches(0.45), col)
        add_textbox(slide, titulo, bx + Inches(0.1), by + Inches(0.05),
                    bw - Inches(0.1), Inches(0.38),
                    font_size=9, bold=True, color=BLANCO)
        # Descripción
        add_textbox(slide, desc, Inches(0.1), by + Inches(0.52), Inches(2.0), Inches(0.42),
                    font_size=7.5, italic=True, color=GRIS_MED)

    frase_cierre(slide, "La propuesta busca velocidad con método: resultados tempranos sin sacrificar estructura.")

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 17 — GOBERNANZA
# ══════════════════════════════════════════════════════════════════════════════
def slide_17(prs):
    slide = blank(prs)
    header_bar(slide, "Gobernanza, Roles y Cadencia de Trabajo", 17)
    headline(slide, "La calidad de la intervención depende tanto del método como de la gobernanza del proyecto.")
    accent_line(slide)
    footer_bar(slide)

    # Organigrama
    # Patrocinador
    add_rect(slide, Inches(4.9), Inches(2.35), Inches(3.5), Inches(0.7), AZUL)
    add_textbox(slide, "PATROCINADOR DEL PROYECTO",
                Inches(4.9), Inches(2.42), Inches(3.5), Inches(0.28),
                font_size=9, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)
    add_textbox(slide, "Alta dirección / Dirección de Comunicación",
                Inches(4.9), Inches(2.7), Inches(3.5), Inches(0.28),
                font_size=8.5, italic=True, color=BLANCO, align=PP_ALIGN.CENTER)
    # Línea vertical
    add_rect(slide, Inches(6.63), Inches(3.08), Inches(0.04), Inches(0.38), AZUL)
    # Mesa núcleo
    add_rect(slide, Inches(3.5), Inches(3.48), Inches(6.3), Inches(0.7), AZUL_MED)
    add_textbox(slide, "MESA NÚCLEO DEL PROYECTO",
                Inches(3.5), Inches(3.55), Inches(6.3), Inches(0.28),
                font_size=9, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)
    add_textbox(slide, "Comunicación · Operación · Jurídico · Área técnica relevante",
                Inches(3.5), Inches(3.83), Inches(6.3), Inches(0.28),
                font_size=8.5, italic=True, color=BLANCO, align=PP_ALIGN.CENTER)
    # Línea
    add_rect(slide, Inches(6.63), Inches(4.2), Inches(0.04), Inches(0.35), AZUL)
    # Equipo Discursa
    add_rect(slide, Inches(4.0), Inches(4.57), Inches(5.3), Inches(0.7), RGBColor(0x1A,0x7A,0x3C))
    add_textbox(slide, "EQUIPO DISCURSA",
                Inches(4.0), Inches(4.64), Inches(5.3), Inches(0.28),
                font_size=9, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)
    add_textbox(slide, "Directora de cuenta · Especialista en crisis · Especialista AEO/ESG",
                Inches(4.0), Inches(4.92), Inches(5.3), Inches(0.28),
                font_size=8.5, italic=True, color=BLANCO, align=PP_ALIGN.CENTER)

    # Cadencia
    cadencia = [
        ("Comité semanal",           "60 min con equipo de comunicación Pemex. Seguimiento operativo."),
        ("Revisión ejecutiva",        "Quincenal, 90 min. Avances, riesgos y decisiones estratégicas."),
        ("Canal de escalamiento",     "Disponible para incidentes críticos en cualquier momento."),
        ("Criterios pre-aprobados",   "Vocería y mensajes definidos de antemano para escenarios prioritarios."),
    ]
    add_textbox(slide, "CADENCIA DE TRABAJO",
                Inches(0.5), Inches(2.45), Inches(2.8), Inches(0.35),
                font_size=10, bold=True, color=AZUL)
    for i, (tipo, desc) in enumerate(cadencia):
        by = Inches(2.88) + i * Inches(0.7)
        add_rect(slide, Inches(0.5), by, Inches(2.7), Inches(0.6), GRIS_CLR)
        add_rect(slide, Inches(0.5), by, Inches(0.1), Inches(0.6), ROJO)
        add_textbox(slide, tipo, Inches(0.68), by + Inches(0.06), Inches(2.4), Inches(0.25),
                    font_size=9, bold=True, color=AZUL)
        add_textbox(slide, desc, Inches(0.68), by + Inches(0.32), Inches(2.4), Inches(0.25),
                    font_size=8.5, color=GRIS_OSC)

    frase_cierre(slide, "Sin una gobernanza clara, incluso una buena estrategia puede quedarse sin capacidad de ejecución.")

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 18 — INDICADORES DE ÉXITO
# ══════════════════════════════════════════════════════════════════════════════
def slide_18(prs):
    slide = blank(prs)
    header_bar(slide, "Indicadores de Desempeño y Recuperación", 18)
    headline(slide, "El éxito debe medirse en capacidad de respuesta, consistencia de mensaje y reducción de vulnerabilidad reputacional.")
    accent_line(slide)
    footer_bar(slide)

    kpis = [
        ("01", "Tiempo de activación",   "Tiempo de activación y respuesta ante incidente reputacional.", "< 2 horas"),
        ("02", "Consistencia de mensajes","Coherencia entre voceros y áreas en incidentes monitoreados.", "> 90%"),
        ("03", "Incidentes con protocolo","Incidentes gestionados con protocolo vs. sin protocolo.", "100%"),
        ("04", "Calidad de cobertura",    "Reducción de contradicciones, vacíos o silencios costosos.", "-40%"),
        ("05", "Percepción de públicos",  "Percepción de públicos críticos en entrevistas ad hoc.", "+10 pts"),
        ("06", "Uso del tablero",         "Uso efectivo del tablero de alertas y del comité de crisis.", "Semanal"),
    ]
    # Encabezados
    for j, (text, w, x) in enumerate(zip(
        ["#", "Indicador", "Descripción", "Meta"],
        [0.55, 2.8, 7.0, 2.0],
        [0.5, 1.1, 3.95, 11.05]
    )):
        add_rect(slide, Inches(x), Inches(2.35), Inches(w), Inches(0.38), AZUL)
        add_textbox(slide, text, Inches(x + 0.08), Inches(2.42), Inches(w - 0.1), Inches(0.25),
                    font_size=9.5, bold=True, color=BLANCO)

    for i, (num, nombre, desc, meta) in enumerate(kpis):
        by = Inches(2.75) + i * Inches(0.58)
        bg = GRIS_CLR if i % 2 == 0 else BLANCO
        for x, w in zip([0.5, 1.1, 3.95, 11.05], [0.55, 2.8, 7.0, 2.0]):
            add_rect(slide, Inches(x), by, Inches(w), Inches(0.56), bg)
        add_textbox(slide, num, Inches(0.58), by + Inches(0.13), Inches(0.4), Inches(0.3),
                    font_size=10, bold=True, color=ROJO, align=PP_ALIGN.CENTER)
        add_textbox(slide, nombre, Inches(1.2), by + Inches(0.13), Inches(2.6), Inches(0.3),
                    font_size=9.5, bold=True, color=AZUL)
        add_textbox(slide, desc, Inches(4.05), by + Inches(0.13), Inches(6.8), Inches(0.35),
                    font_size=9.5, color=GRIS_OSC)
        add_rect(slide, Inches(11.05), by, Inches(2.0), Inches(0.56),
                 RGBColor(0x1A,0x7A,0x3C))
        add_textbox(slide, meta, Inches(11.1), by + Inches(0.13), Inches(1.85), Inches(0.3),
                    font_size=10, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)

    frase_cierre(slide, "La primera señal de éxito no es el aplauso; es que la organización responde mejor bajo presión.")

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 19 — INVERSIÓN
# ══════════════════════════════════════════════════════════════════════════════
def slide_19(prs):
    slide = blank(prs)
    header_bar(slide, "Modalidades Comerciales e Inversión", 19)
    headline(slide, "La propuesta puede presentarse en formato base, ampliado o de acompañamiento mensual, según el nivel de profundidad requerido.")
    accent_line(slide)
    footer_bar(slide)

    opciones = [
        ("OPCIÓN A",
         "Diagnóstico +\nArquitectura Mínima Viable",
         ["Fases 1 y 2 del modelo de intervención",
          "Diagnóstico ejecutivo + narrativa + mensajes",
          "Entrega en 8 semanas"],
         "Ideal para entrada rápida al proyecto",
         AZUL_MED),
        ("OPCIÓN B  ★ RECOMENDADA",
         "Proyecto Integral",
         ["Incluye las 4 fases completas",
          "Diagnóstico + arquitectura + protocolos\n+ entrenamiento + acompañamiento inicial",
          "Entrega en 16 semanas"],
         "Paquete de mayor impacto y permanencia",
         AZUL),
        ("OPCIÓN C",
         "Acompañamiento\nMensual Continuo",
         ["Monitoreo, comité y ajuste reputacional",
          "Soporte ante incidentes en tiempo real",
          "Modalidad por retención mensual"],
         "Complemento de Opción A o B",
         RGBColor(0x1A,0x7A,0x3C)),
    ]
    for i, (titulo, subtitulo, puntos, nota_txt, col) in enumerate(opciones):
        bx = Inches(0.5) + i * Inches(4.28)
        # Header
        add_rect(slide, bx, Inches(2.35), Inches(4.1), Inches(0.55), col)
        add_textbox(slide, titulo, bx + Inches(0.15), Inches(2.42), Inches(3.8), Inches(0.35),
                    font_size=10, bold=True, color=BLANCO)
        # Cuerpo
        add_rect(slide, bx, Inches(2.92), Inches(4.1), Inches(3.05), GRIS_CLR)
        add_rect(slide, bx, Inches(2.92), Inches(0.1), Inches(3.05), col)
        add_textbox(slide, subtitulo, bx + Inches(0.2), Inches(3.0), Inches(3.7), Inches(0.7),
                    font_size=11, bold=True, color=AZUL)
        for j, pt in enumerate(puntos):
            add_textbox(slide, f"→  {pt}",
                        bx + Inches(0.2), Inches(3.78) + j * Inches(0.62),
                        Inches(3.7), Inches(0.55), font_size=9.5, color=GRIS_OSC)
        # Inversión placeholder
        add_rect(slide, bx, Inches(5.75), Inches(4.1), Inches(0.55), col)
        add_textbox(slide, "INVERSIÓN: [A definir]",
                    bx + Inches(0.15), Inches(5.82), Inches(3.8), Inches(0.35),
                    font_size=10, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)
        # Nota
        add_textbox(slide, nota_txt, bx + Inches(0.15), Inches(6.33), Inches(3.8), Inches(0.28),
                    font_size=8, italic=True, color=GRIS_MED)

    frase_cierre(slide, "La recomendación comercial es vender primero valor y arquitectura; el número entra mejor cuando el problema ya está correctamente enmarcado.")

# ══════════════════════════════════════════════════════════════════════════════
#  LÁMINA 20 — CIERRE / SIGUIENTE PASO
# ══════════════════════════════════════════════════════════════════════════════
def slide_20(prs):
    slide = blank(prs)
    # Fondo azul completo
    add_rect(slide, 0, 0, W, H, AZUL)
    add_rect(slide, 0, H - Inches(0.5), W, Inches(0.5), ROJO)

    add_textbox(slide, "20", Inches(0.4), Inches(0.3), Inches(0.7), Inches(0.55),
                font_size=24, bold=True, color=ROJO)
    add_rect(slide, Inches(1.15), Inches(0.3), Inches(0.04), Inches(0.5), ROJO)
    add_textbox(slide, "SIGUIENTE PASO PROPUESTO",
                Inches(1.3), Inches(0.3), Inches(9), Inches(0.5),
                font_size=18, bold=True, color=BLANCO)

    add_textbox(slide,
                "La mejor forma de empezar es acordar un arranque breve,\n"
                "con patrocinio claro y alcance validado.",
                Inches(0.7), Inches(1.1), Inches(11.5), Inches(0.9),
                font_size=16, italic=True, color=RGBColor(0xCC,0xDD,0xFF))

    pasos = [
        ("01", "Aprobación de alcance y modalidad comercial", ROJO),
        ("02", "Designación de contraparte y mesa núcleo en Pemex", RGBColor(0xCC,0x88,0x00)),
        ("03", "Arranque de Fase 1: levantamiento y acceso a insumos", RGBColor(0x1A,0x7A,0x3C)),
        ("04", "Entrega de diagnóstico ejecutivo inicial en las primeras 4 semanas", AZUL_MED),
    ]
    for i, (num, texto, col) in enumerate(pasos):
        by = Inches(2.25) + i * Inches(0.88)
        add_rect(slide, Inches(0.7), by, Inches(0.65), Inches(0.65), col)
        add_textbox(slide, num, Inches(0.7), by + Inches(0.13), Inches(0.65), Inches(0.38),
                    font_size=14, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)
        add_rect(slide, Inches(1.4), by + Inches(0.1), Inches(10.5), Inches(0.45),
                 RGBColor(0x14, 0x38, 0x60))
        add_textbox(slide, texto, Inches(1.55), by + Inches(0.17), Inches(10.2), Inches(0.32),
                    font_size=11.5, color=BLANCO)

    # Frase de cierre
    add_rect(slide, Inches(0.7), Inches(6.0), Inches(12.0), Inches(0.85), RGBColor(0x0A,0x1E,0x38))
    add_textbox(slide,
                '"La conversación correcta no es si Pemex tiene un problema reputacional;\n'
                'la conversación correcta es cómo se gestiona antes de la próxima presión crítica."',
                Inches(0.85), Inches(6.1), Inches(11.7), Inches(0.7),
                font_size=10.5, italic=True, color=RGBColor(0xCC,0xDD,0xFF))

    add_textbox(slide, "DISCURSA  ·  Comunicación Estratégica Aumentada con Inteligencia Artificial  ·  Marzo 2026",
                Inches(0.7), H - Inches(0.42), Inches(12.0), Inches(0.28),
                font_size=8, color=BLANCO, align=PP_ALIGN.CENTER)

# ══════════════════════════════════════════════════════════════════════════════
#  MAIN
# ══════════════════════════════════════════════════════════════════════════════
def build():
    prs = Presentation()
    prs.slide_width  = W
    prs.slide_height = H

    builders = [
        slide_01, slide_02, slide_03, slide_04, slide_05,
        slide_06, slide_07, slide_08, slide_09, slide_10,
        slide_11, slide_12, slide_13, slide_14, slide_15,
        slide_16, slide_17, slide_18, slide_19, slide_20,
    ]
    for i, fn in enumerate(builders, 1):
        print(f"  Generando lámina {i:02d}...")
        fn(prs)

    out = "/Users/raulhermosillocarmona/Klebher/Proyectos/PEMEX/DISCURSA-pemex-crisis-reputacional-deck-v1.pptx"
    prs.save(out)
    print(f"\n✓ Deck generado: {out}")
    print(f"  20 láminas · Formato 16:9 · Paleta Discursa / PEMEX")

if __name__ == "__main__":
    build()
