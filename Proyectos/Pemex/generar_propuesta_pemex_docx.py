"""
Generador de Propuesta de Servicios PEMEX en formato Word
Discursa — Comunicación Estratégica Aumentada con IA
"""

from docx import Document
from docx.shared import Pt, Cm, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import copy

# ─── PALETA DE COLORES ────────────────────────────────────────────────────────
AZUL_DISCURSA   = RGBColor(0x09, 0x2A, 0x4A)   # #092A4A — Encabezados
ROJO_PEMEX      = RGBColor(0xCE, 0x11, 0x26)   # #CE1126 — Acento estratégico
GRIS_OSCURO     = RGBColor(0x1A, 0x1A, 0x1A)   # #1A1A1A — Cuerpo
GRIS_CLARO      = RGBColor(0xF2, 0xF4, 0xF7)   # #F2F4F7 — Fondo tabla header
BLANCO          = RGBColor(0xFF, 0xFF, 0xFF)
AZUL_MEDIO      = RGBColor(0x1A, 0x4A, 0x8A)   # Sub-encabezados

# ─── TIPOGRAFÍA ───────────────────────────────────────────────────────────────
FUENTE_TITULO   = "Garamond"
FUENTE_CUERPO   = "Garamond"
FUENTE_TABLA    = "Arial"

# ─── HELPERS ──────────────────────────────────────────────────────────────────

def set_cell_bg(cell, hex_color: str):
    """Establece color de fondo de celda."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)

def set_cell_borders(cell, color="092A4A"):
    """Pone borde inferior a una celda."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    for side in ['bottom']:
        border = OxmlElement(f'w:{side}')
        border.set(qn('w:val'), 'single')
        border.set(qn('w:sz'), '6')
        border.set(qn('w:space'), '0')
        border.set(qn('w:color'), color)
        tcBorders.append(border)
    tcPr.append(tcBorders)

def add_horizontal_rule(doc, color="092A4A"):
    """Inserta línea horizontal decorativa."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '8')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), color)
    pBdr.append(bottom)
    pPr.append(pBdr)
    return p

def titulo_principal(doc, texto, color=None):
    """H1 — Azul Discursa, centrado."""
    if color is None:
        color = AZUL_DISCURSA
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(texto)
    run.font.name = FUENTE_TITULO
    run.font.size = Pt(22)
    run.font.bold = True
    run.font.color.rgb = color
    return p

def titulo_seccion(doc, numero, titulo):
    """H2 — Número en rojo, título en azul."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(6)
    run_num = p.add_run(f"SECCIÓN {numero}  —  ")
    run_num.font.name = FUENTE_TITULO
    run_num.font.size = Pt(13)
    run_num.font.bold = True
    run_num.font.color.rgb = ROJO_PEMEX
    run_titulo = p.add_run(titulo.upper())
    run_titulo.font.name = FUENTE_TITULO
    run_titulo.font.size = Pt(13)
    run_titulo.font.bold = True
    run_titulo.font.color.rgb = AZUL_DISCURSA
    return p

def titulo_modulo(doc, codigo, nombre):
    """Encabezado de módulo de servicio."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(4)
    run_cod = p.add_run(f"{codigo}  ")
    run_cod.font.name = FUENTE_TITULO
    run_cod.font.size = Pt(12)
    run_cod.font.bold = True
    run_cod.font.color.rgb = ROJO_PEMEX
    run_nom = p.add_run(nombre)
    run_nom.font.name = FUENTE_TITULO
    run_nom.font.size = Pt(12)
    run_nom.font.bold = True
    run_nom.font.color.rgb = AZUL_DISCURSA
    return p

def subtitulo(doc, texto):
    """H3 — Azul medio."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(3)
    run = p.add_run(texto)
    run.font.name = FUENTE_TITULO
    run.font.size = Pt(11)
    run.font.bold = True
    run.font.color.rgb = AZUL_MEDIO
    return p

def cuerpo(doc, texto, bold_phrases=None, italic=False):
    """Párrafo de cuerpo estándar."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.first_line_indent = Pt(0)
    run = p.add_run(texto)
    run.font.name = FUENTE_CUERPO
    run.font.size = Pt(10.5)
    run.font.color.rgb = GRIS_OSCURO
    run.font.italic = italic
    return p

def bullet(doc, texto, negrita_inicio=None):
    """Viñeta con bullet personalizado."""
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.left_indent = Cm(0.8)
    if negrita_inicio and texto.startswith(negrita_inicio):
        rest = texto[len(negrita_inicio):]
        run_b = p.add_run(negrita_inicio)
        run_b.font.name = FUENTE_CUERPO
        run_b.font.size = Pt(10.5)
        run_b.font.bold = True
        run_b.font.color.rgb = AZUL_DISCURSA
        run_r = p.add_run(rest)
        run_r.font.name = FUENTE_CUERPO
        run_r.font.size = Pt(10.5)
        run_r.font.color.rgb = GRIS_OSCURO
    else:
        run = p.add_run(texto)
        run.font.name = FUENTE_CUERPO
        run.font.size = Pt(10.5)
        run.font.color.rgb = GRIS_OSCURO
    return p

def tabla_datos(doc, headers, rows, col_widths=None):
    """Tabla estilizada con header azul y filas alternadas."""
    n_cols = len(headers)
    t = doc.add_table(rows=1 + len(rows), cols=n_cols)
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.LEFT

    # Header
    hdr = t.rows[0]
    for i, h in enumerate(headers):
        cell = hdr.cells[i]
        set_cell_bg(cell, "092A4A")
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run = p.add_run(h)
        run.font.name = FUENTE_TABLA
        run.font.size = Pt(9)
        run.font.bold = True
        run.font.color.rgb = BLANCO

    # Filas de datos
    for r_idx, row_data in enumerate(rows):
        bg = "FFFFFF" if r_idx % 2 == 0 else "F2F4F7"
        row = t.rows[r_idx + 1]
        for c_idx, cell_text in enumerate(row_data):
            cell = row.cells[c_idx]
            set_cell_bg(cell, bg)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            is_first_col = (c_idx == 0)
            if cell_text.startswith("**") and "**" in cell_text[2:]:
                inner = cell_text.strip("**").split("**")[0]
                run = p.add_run(inner)
                run.font.bold = is_first_col
                run.font.name = FUENTE_TABLA
                run.font.size = Pt(9)
                run.font.color.rgb = AZUL_DISCURSA if is_first_col else GRIS_OSCURO
            else:
                run = p.add_run(cell_text)
                run.font.name = FUENTE_TABLA
                run.font.size = Pt(9)
                run.font.bold = is_first_col
                run.font.color.rgb = AZUL_DISCURSA if is_first_col else GRIS_OSCURO

    # Anchos de columna
    if col_widths:
        for row in t.rows:
            for i, w in enumerate(col_widths):
                row.cells[i].width = Cm(w)

    return t

def caja_entregables(doc, items):
    """Caja visual para entregables de módulo."""
    p_label = doc.add_paragraph()
    p_label.paragraph_format.space_before = Pt(8)
    p_label.paragraph_format.space_after = Pt(2)
    run = p_label.add_run("ENTREGABLES")
    run.font.name = FUENTE_TABLA
    run.font.size = Pt(8)
    run.font.bold = True
    run.font.color.rgb = ROJO_PEMEX

    for item in items:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.left_indent = Cm(0.5)
        run_arrow = p.add_run("→  ")
        run_arrow.font.name = FUENTE_TABLA
        run_arrow.font.size = Pt(9)
        run_arrow.font.color.rgb = ROJO_PEMEX
        run_text = p.add_run(item)
        run_text.font.name = FUENTE_CUERPO
        run_text.font.size = Pt(9.5)
        run_text.font.color.rgb = GRIS_OSCURO

def plazo_badge(doc, texto):
    """Línea de plazo al final del módulo."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(5)
    p.paragraph_format.space_after = Pt(8)
    run_lbl = p.add_run("PLAZO:  ")
    run_lbl.font.name = FUENTE_TABLA
    run_lbl.font.size = Pt(9)
    run_lbl.font.bold = True
    run_lbl.font.color.rgb = AZUL_DISCURSA
    run_val = p.add_run(texto)
    run_val.font.name = FUENTE_TABLA
    run_val.font.size = Pt(9)
    run_val.font.color.rgb = GRIS_OSCURO

# ─── DOCUMENTO ────────────────────────────────────────────────────────────────

def build_document():
    doc = Document()

    # Márgenes
    for section in doc.sections:
        section.left_margin   = Cm(3.0)
        section.right_margin  = Cm(2.5)
        section.top_margin    = Cm(2.5)
        section.bottom_margin = Cm(2.5)

    # ── PORTADA ──────────────────────────────────────────────────────────────
    doc.add_paragraph()
    doc.add_paragraph()

    p_marca = doc.add_paragraph()
    p_marca.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_d = p_marca.add_run("DISCURSA")
    run_d.font.name = FUENTE_TITULO
    run_d.font.size = Pt(30)
    run_d.font.bold = True
    run_d.font.color.rgb = AZUL_DISCURSA

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_s = p_sub.add_run("Comunicación Estratégica Aumentada con Inteligencia Artificial")
    run_s.font.name = FUENTE_TITULO
    run_s.font.size = Pt(11)
    run_s.font.color.rgb = AZUL_MEDIO
    run_s.font.italic = True

    doc.add_paragraph()
    add_horizontal_rule(doc, "CE1126")
    doc.add_paragraph()

    titulo_principal(doc, "PROPUESTA DE SERVICIOS", AZUL_DISCURSA)
    titulo_principal(doc, "GERENCIA DE CRISIS REPUTACIONAL MULTIDIMENSIONAL", ROJO_PEMEX)

    doc.add_paragraph()

    p_cliente = doc.add_paragraph()
    p_cliente.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_c = p_cliente.add_run("Petróleos Mexicanos — PEMEX")
    run_c.font.name = FUENTE_TITULO
    run_c.font.size = Pt(14)
    run_c.font.bold = True
    run_c.font.color.rgb = GRIS_OSCURO

    doc.add_paragraph()
    add_horizontal_rule(doc, "092A4A")
    doc.add_paragraph()

    # Metadatos
    meta_data = [
        ("Preparado por", "Discursa — Comunicación Estratégica Aumentada con IA"),
        ("Fecha",         "Marzo 2026"),
        ("Versión",       "1.0"),
        ("Clasificación", "Confidencial — Uso exclusivo de destinatarios autorizados"),
    ]
    for etiqueta, valor in meta_data:
        p_m = doc.add_paragraph()
        p_m.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run_lbl = p_m.add_run(f"{etiqueta}:  ")
        run_lbl.font.name = FUENTE_TABLA
        run_lbl.font.size = Pt(9)
        run_lbl.font.bold = True
        run_lbl.font.color.rgb = AZUL_DISCURSA
        run_val = p_m.add_run(valor)
        run_val.font.name = FUENTE_TABLA
        run_val.font.size = Pt(9)
        run_val.font.color.rgb = GRIS_OSCURO

    doc.add_page_break()

    # ── CARTA DE PRESENTACIÓN ─────────────────────────────────────────────────
    titulo_principal(doc, "CARTA DE PRESENTACIÓN", AZUL_DISCURSA)
    add_horizontal_rule(doc)
    doc.add_paragraph()

    cuerpo(doc, "Ciudad de México, marzo de 2026")
    cuerpo(doc, "Estimada Dirección General de Petróleos Mexicanos:")
    doc.add_paragraph()

    cuerpo(doc, "La reputación de una institución no se pierde de golpe. Se erosiona en silencio, dimensión por dimensión, hasta que el costo de no actuar supera con creces el de cualquier intervención. PEMEX ha llegado a ese punto.")
    cuerpo(doc, "No lo decimos con ligereza. Lo decimos porque hemos analizado con profundidad el estado actual de la percepción pública e institucional de la empresa: los números financieros que los mercados leen como señales de alarma, los datos de seguridad que las agencias calificadoras traducen en riesgo ESG crítico, la caída sostenida en los rankings de valor de marca, y —lo que más nos preocupa— la manera en que los modelos de inteligencia artificial están describiendo a PEMEX hoy, en este momento, ante millones de consultas globales.")
    cuerpo(doc, "Discursa es una agencia de comunicación estratégica aumentada con inteligencia artificial. No somos una agencia de relaciones públicas convencional. Nuestro enfoque es diferente porque la crisis de PEMEX también es diferente: es una crisis que ocurre simultáneamente en el ecosistema humano —medios, opinión pública, trabajadores, ciudadanos— y en el ecosistema algorítmico —los motores de respuesta de IA que hoy median cómo inversores, periodistas, funcionarios y ciudadanos del mundo conocen y evalúan a la empresa.")

    p_dest = doc.add_paragraph()
    p_dest.paragraph_format.space_before = Pt(8)
    p_dest.paragraph_format.space_after = Pt(8)
    run_d = p_dest.add_run("Gestionar solo uno de los dos ecosistemas es gestionar la mitad de la crisis.")
    run_d.font.name = FUENTE_TITULO
    run_d.font.size = Pt(12)
    run_d.font.bold = True
    run_d.font.italic = True
    run_d.font.color.rgb = ROJO_PEMEX

    cuerpo(doc, "Esta propuesta describe nuestra metodología, los módulos de servicio que ofrecemos y la hoja de ruta que recomendamos para los próximos doce meses. No prometemos milagros. Prometemos rigor, estrategia y resultados medibles.")
    cuerpo(doc, "Estamos listos para comenzar cuando PEMEX lo esté.")

    doc.add_paragraph()
    p_firma = doc.add_paragraph()
    run_f1 = p_firma.add_run("Discursa\n")
    run_f1.font.name = FUENTE_TITULO
    run_f1.font.size = Pt(11)
    run_f1.font.bold = True
    run_f1.font.color.rgb = AZUL_DISCURSA
    run_f2 = p_firma.add_run("Comunicación Estratégica Aumentada con Inteligencia Artificial")
    run_f2.font.name = FUENTE_TITULO
    run_f2.font.size = Pt(10)
    run_f2.font.color.rgb = AZUL_MEDIO
    run_f2.font.italic = True

    doc.add_page_break()

    # ── SECCIÓN 1 — DIAGNÓSTICO ───────────────────────────────────────────────
    titulo_seccion(doc, "1", "DIAGNÓSTICO: LA CRISIS COMO SISTEMA")
    add_horizontal_rule(doc)

    subtitulo(doc, "1.1  Una crisis que no es de imagen, sino de confianza")
    cuerpo(doc, "La tendencia en comunicación institucional es tratar las crisis de reputación como problemas de imagen: cuestiones de narrativa, de relato, de encuadre mediático. Esa lectura es insuficiente cuando la brecha entre la narrativa y la realidad operativa es tan amplia como en el caso de PEMEX.")
    cuerpo(doc, "La crisis reputacional de Petróleos Mexicanos es el resultado de fallas estructurales acumuladas en cinco dimensiones simultáneas, que la comunicación no puede sustituir pero sí puede gestionar estratégicamente para evitar que se profundice y para crear las condiciones de posibilidad de su reversión.")

    subtitulo(doc, "1.2  Las cinco dimensiones de la crisis")

    tabla_datos(doc,
        headers=["Dimensión", "Datos clave", "Impacto reputacional"],
        rows=[
            ["Financiero",        "Deuda $97.6B USD; pérdida neta $780B pesos (2024); 1.77 pesos de apoyo gubernamental por cada peso contribuido",  "Percepción de insolvencia técnica; PEMEX como carga fiscal"],
            ["Producción",        "Mínimo histórico de 46 años: 1.635 Mbd (-7% vs 2024); refinación con pérdida operativa de $282B pesos",             "Narrativa oficial de rescate contradicha por los hechos"],
            ["Seguridad / ESG",   "11,995 riesgos críticos; -62% presupuesto mantenimiento; 3ª petrolera más riesgosa del mundo (Moody's ESG)",        "Bloqueo a financiamiento verde; presión de inversores institucionales"],
            ["Gobernanza",        "Cambio jurídico a empresa pública; sindicato blindado; pensiones >$90B pesos anuales",                              "Desconfianza de mercados internacionales; interferencia política percibida"],
            ["Marca",             "De #1 a #18 en LATAM (Brand Finance); percentil 17 en CSRHub",                                                     "Pérdida del valor simbólico del activo intangible"],
        ],
        col_widths=[3.5, 7.0, 6.0]
    )

    doc.add_paragraph()

    for dim_txt in [
        "Dimensión Financiera: PEMEX cerró 2024 con una deuda financiera de aproximadamente 97.6 mil millones de dólares, creciendo 10.3% a pesar de las inyecciones de capital gubernamental. El 45% de esa deuda vence en los próximos tres años. La pérdida neta de 780.6 mil millones de pesos en 2024 contrasta con la utilidad reportada el año anterior, revelando una volatilidad que los mercados internacionales leen como señal de inestabilidad estructural. Por cada peso que PEMEX contribuye a los ingresos federales, requiere 1.77 pesos de apoyo gubernamental.",
        "Dimensión de Producción: En 2025, PEMEX registró su nivel de producción más bajo en 46 años: 1.635 millones de barriles diarios, un 7% por debajo de 2024. El Plan Estratégico 2025–2035 establece una meta de 1.8 Mbd, pero la brecha operativa actual es de 9.2%. El segmento de refinación reportó una pérdida de operación de 282 mil millones de pesos en 2024.",
        "Dimensión de Seguridad y ESG: PEMEX ocupa el tercer lugar como la petrolera más riesgosa del mundo en criterios ESG según Moody's. El presupuesto de mantenimiento cayó 62% en términos reales entre 2013 y 2025. Los riesgos operativos pendientes escalaron de 5,523 en 2017 a 11,995 en 2025 —un incremento del 117%. Las pérdidas por huachicol en 2025 ascendieron a 23,491 millones de pesos.",
        "Dimensión de Gobernanza: Moody's ha identificado el riesgo de gobernanza como factor determinante en la calificación crediticia, señalando que la estrategia de la empresa está supeditada a objetivos políticos del gobierno central. La estructura sindical rígida del STPRM limita el alcance de las reformas operativas.",
        "Dimensión de Marca: En 2019, PEMEX era la marca más valiosa de México y de América Latina. En 2025, ocupa el séptimo lugar en México y el décimo octavo en LATAM, superada por marcas de consumo masivo.",
    ]:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.left_indent = Cm(0.5)
        partes = dim_txt.split(":", 1)
        run_b = p.add_run(partes[0] + ":")
        run_b.font.name = FUENTE_CUERPO
        run_b.font.size = Pt(10.5)
        run_b.font.bold = True
        run_b.font.color.rgb = AZUL_DISCURSA
        run_r = p.add_run(partes[1])
        run_r.font.name = FUENTE_CUERPO
        run_r.font.size = Pt(10.5)
        run_r.font.color.rgb = GRIS_OSCURO

    subtitulo(doc, "1.3  La dimensión invisible: la crisis algorítmica")
    cuerpo(doc, "Existe una sexta dimensión que el análisis convencional pasa por alto: la manera en que los modelos de lenguaje de inteligencia artificial —ChatGPT, Gemini, Perplexity, Claude— describen a PEMEX ante las decenas de millones de consultas globales que reciben cada día.")
    cuerpo(doc, "Cuando un analista en Londres, un inversionista en Tokio o un funcionario en Washington le pregunta a ChatGPT cuál es la situación de PEMEX, la respuesta que recibe no es un artículo de periódico. Es una síntesis generada algorítmicamente a partir de todo el corpus textual que el modelo procesó durante su entrenamiento. Y ese corpus está saturado de las narrativas negativas acumuladas: quiebra técnica, producción en declive, riesgo ESG severo, interferencia política.")

    p_dest2 = doc.add_paragraph()
    p_dest2.paragraph_format.space_before = Pt(8)
    p_dest2.paragraph_format.space_after = Pt(8)
    run_d2 = p_dest2.add_run("Gestionar la crisis reputacional de PEMEX sin gestionar su crisis algorítmica es gestionar solo la mitad de la amenaza.")
    run_d2.font.name = FUENTE_TITULO
    run_d2.font.size = Pt(11)
    run_d2.font.bold = True
    run_d2.font.italic = True
    run_d2.font.color.rgb = ROJO_PEMEX

    doc.add_page_break()

    # ── SECCIÓN 2 — MARCO ESTRATÉGICO ─────────────────────────────────────────
    titulo_seccion(doc, "2", "MARCO ESTRATÉGICO DISCURSA")
    add_horizontal_rule(doc)

    subtitulo(doc, "2.1  La tesis central: dos ecosistemas, una estrategia")
    cuerpo(doc, "La reputación de PEMEX se reconstruye en dos ecosistemas simultáneos:")
    bullet(doc, "Ecosistema humano: ciudadanos mexicanos, trabajadores, periodistas, legisladores, organizaciones de la sociedad civil. Responde a narrativas emocionales, identitarias y a la consistencia entre el discurso institucional y la realidad operativa percibida.")
    bullet(doc, "Ecosistema algorítmico: modelos de lenguaje, motores de respuesta de IA, sistemas de análisis automatizado de riesgo ESG. Responde a corpus textuales densos, coherentes, con conceptos bien definidos y publicados en fuentes de alta credibilidad indexable.")
    cuerpo(doc, "Diseñar mensajes solo para el ecosistema humano produce impacto inmediato sin huella durable. Diseñar solo para el algorítmico produce presencia técnica sin resonancia ciudadana. La estrategia ganadora diseña para ambos simultáneamente. A esta capacidad Discursa la llama Comunicación de Inteligencia Dual (CID).")

    subtitulo(doc, "2.2  Los tres frameworks aplicados al caso PEMEX")

    for framework in [
        ("Framework IAR — Invisibilidad (y Visibilidad Errónea) Algorítmica Reputacional",
         "La condición algorítmica de PEMEX no es de invisibilidad total: la empresa es mencionada frecuentemente por los modelos de IA. Su problema es de Visibilidad Errónea (IAR-VE): el modelo la menciona, pero dentro de un marco narrativo dominado por las dimensiones negativas de su crisis. El Diagnóstico Institucional (Módulo 1) determinará con precisión el perfil IAR de PEMEX y diseñará la estrategia de corrección."),
        ("Framework CID — Comunicación de Inteligencia Dual",
         "PEMEX comunica simultáneamente a dos audiencias con lógicas radicalmente distintas: ciudadanos mexicanos (audiencia emocional e identitaria) e inversores y agencias calificadoras internacionales (audiencia analítica y algorítmica). Cada comunicación debe ser diseñada para resonar con ambas, aunque con énfasis y canales distintos."),
        ("Framework PVA — Perfil de Voz Institucional",
         "PEMEX habla por muchas voces: la Dirección General, los directores de área, los voceros regionales, el equipo de redes sociales, los comunicados oficiales, los reportes ESG. Sin un sistema formal que gobierne la coherencia de esas voces, el corpus comunicativo produce señales contradictorias que los modelos de IA consolidan en representaciones difusas. El PVA es el sistema que define, documenta y gobierna la identidad comunicativa de la institución."),
    ]:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(2)
        run_t = p.add_run(framework[0])
        run_t.font.name = FUENTE_CUERPO
        run_t.font.size = Pt(10.5)
        run_t.font.bold = True
        run_t.font.color.rgb = AZUL_DISCURSA
        cuerpo(doc, framework[1])

    subtitulo(doc, "2.3  Lecciones de pares globales")

    for caso in [
        ("Petrobras (Brasil) — El modelo de la transparencia radical",
         "Tras el escándalo Lava Jato, Petrobras reconstruyó su reputación no con relaciones públicas sino con transparencia radical y compliance: triplicó su divulgación en anticorrupción, estableció un programa de compliance con tres pilares (prevención, detección, remediación) y volvió a los foros de integridad del FEM. Clave: la narrativa de recuperación fue respaldada por acción operativa verificable."),
        ("Equinor (Noruega) — El modelo del reposicionamiento estratégico",
         "La petrolera estatal noruega transformó su crisis de legitimidad ESG en una reposición estratégica. El cambio de nombre de Statoil a Equinor fue respaldado con inversión real del 15–20% de capex en energías renovables. La coherencia entre nombre, acción e inversión fue lo que evitó la acusación de greenwashing."),
        ("BP (UK) — El anti-modelo",
         "El CEO de BP tras Deepwater Horizon minimizó el impacto, expresó deseos personales en medio de una tragedia humana y mantuvo incoherencia absoluta entre el discurso de sostenibilidad y la realidad operativa. La reputación de BP nunca se recuperó completamente. PEMEX tiene la misma disyuntiva: puede ser Petrobras o puede ser BP."),
    ]:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.left_indent = Cm(0.5)
        run_t = p.add_run(caso[0])
        run_t.font.name = FUENTE_CUERPO
        run_t.font.size = Pt(10.5)
        run_t.font.bold = True
        run_t.font.color.rgb = AZUL_MEDIO
        cuerpo_p = doc.add_paragraph()
        cuerpo_p.paragraph_format.left_indent = Cm(0.5)
        cuerpo_p.paragraph_format.space_before = Pt(1)
        cuerpo_p.paragraph_format.space_after = Pt(4)
        run_c = cuerpo_p.add_run(caso[1])
        run_c.font.name = FUENTE_CUERPO
        run_c.font.size = Pt(10.5)
        run_c.font.color.rgb = GRIS_OSCURO

    doc.add_page_break()

    # ── SECCIÓN 3 — MÓDULOS DE SERVICIO ──────────────────────────────────────
    titulo_seccion(doc, "3", "PAQUETE DE SERVICIOS")
    add_horizontal_rule(doc)

    # Overview de módulos
    tabla_datos(doc,
        headers=["Módulo", "Nombre", "Foco", "Plazo"],
        rows=[
            ["M1", "Diagnóstico de Voz Institucional",        "Auditoría algorítmica + análisis de corpus comunicativo",          "21 días"],
            ["M2", "Gestión de Crisis Inmediata",             "Sala de crisis, vocería, narrativa de contención, comunicación interna", "0–90 días"],
            ["M3", "Reconstitución de Presencia Algorítmica", "AEO, corpus denso, publicaciones indexadas, monitoreo IAR",        "Meses 3–12"],
            ["M4", "Programa de Vocería Aumentada",           "PVA institucional + entrenamiento con simulación IAG",             "4 meses"],
            ["M5", "Estrategia ESG Comunicacional",           "Reporte GRI/TCFD, narrativa para agencias calificadoras",          "6 meses"],
        ],
        col_widths=[1.5, 4.5, 7.0, 2.5]
    )

    doc.add_paragraph()

    # Módulo 1
    titulo_modulo(doc, "MÓDULO 1", "Diagnóstico de Voz Institucional")
    cuerpo(doc, "Establecer la línea base completa de la situación comunicativa de PEMEX antes de cualquier intervención.")

    for item in [
        "Auditoría de Presencia Algorítmica (AEO Audit): análisis sistemático de cómo describen a PEMEX los principales LLMs ante consultas financieras, operativas, ESG, de liderazgo y de identidad. Clasificación del perfil IAR de la empresa.",
        "Análisis de corpus comunicativo: revisión de los últimos 24 meses de comunicaciones institucionales para evaluar coherencia de voz, densidad conceptual y alineación estratégica.",
        "Mapeo de stakeholders y narrativas: identificación de los cinco grupos de interés más críticos y las narrativas que cada uno sostiene sobre PEMEX en el ecosistema digital.",
        "Análisis de cobertura mediática estructurada: marcos narrativos dominantes en medios de referencia nacional e internacional.",
    ]:
        bullet(doc, item)

    caja_entregables(doc, [
        "Reporte de Diagnóstico IAR (perfil algorítmico completo)",
        "Mapa de narrativas por stakeholder",
        "Inventario de corpus comunicativo con evaluación de coherencia",
        "Informe ejecutivo con hallazgos y recomendaciones prioritarias",
    ])
    plazo_badge(doc, "21 días hábiles desde el arranque del engagement")

    # Módulo 2
    titulo_modulo(doc, "MÓDULO 2", "Gestión de Crisis Inmediata")
    cuerpo(doc, "Contener el deterioro reputacional activo, estabilizar la narrativa institucional y establecer los protocolos de comunicación de crisis que PEMEX necesita operar de manera permanente.")

    for grupo, items in [
        ("Sala de Crisis y Protocolo de Respuesta", [
            "Diseño del protocolo de comunicación de crisis, incluyendo árbol de decisión para distintos tipos de incidente (financiero, operativo, seguridad industrial, laboral).",
            "Definición de los niveles de escalamiento y los voceros correspondientes por tipo de crisis.",
            "Plantillas de respuesta para los escenarios de mayor probabilidad en los próximos 90 días.",
        ]),
        ("Narrativa de Contención", [
            "Desarrollo del marco narrativo central para la etapa actual: honesto sobre los desafíos, específico sobre las acciones en curso, coherente entre todas las voces institucionales.",
            "Principio rector: nunca menos de lo que la realidad indica, nunca más de lo que las acciones respaldan.",
        ]),
        ("Formación de Voceros", [
            "Programa intensivo de media training para el Director General y los tres voceros institucionales principales.",
            "Entrenamiento específico en manejo de preguntas sobre los cinco ejes de la crisis.",
            "Simulación de entrevistas con escenarios de alta presión (accidente industrial, degradación de calificación, cuestionamiento parlamentario).",
        ]),
        ("Comunicación Interna de Estabilización", [
            "Diagnóstico de la situación comunicativa interna (empleados sindicalizados y de confianza).",
            "Diseño de mensajes clave para la audiencia interna: qué sabe la empresa sobre su situación, qué está haciendo y qué no hará.",
        ]),
    ]:
        subtitulo_grupo = doc.add_paragraph()
        subtitulo_grupo.paragraph_format.space_before = Pt(8)
        subtitulo_grupo.paragraph_format.space_after = Pt(2)
        run_g = subtitulo_grupo.add_run(grupo)
        run_g.font.name = FUENTE_CUERPO
        run_g.font.size = Pt(10.5)
        run_g.font.bold = True
        run_g.font.color.rgb = AZUL_MEDIO
        for item in items:
            bullet(doc, item)

    caja_entregables(doc, [
        "Protocolo de Crisis PEMEX v1.0 (manual operativo)",
        "Marco narrativo de contención con mensajes clave por stakeholder",
        "3 sesiones de media training intensivo (Director General + voceros)",
        "Plan de comunicación interna Q2 2026",
    ])
    plazo_badge(doc, "90 días")

    doc.add_page_break()

    # Módulo 3
    titulo_modulo(doc, "MÓDULO 3", "Reconstitución de Presencia Algorítmica")
    cuerpo(doc, "Revertir la representación algorítmica adversa de PEMEX en los modelos de lenguaje mediante la construcción sistemática de corpus textual denso, coherente y publicado en fuentes de alta credibilidad indexable.")

    for grupo, items in [
        ("Arquitectura de corpus institucional", [
            "Diseño del plan de producción de contenido de largo aliento: reportes temáticos, whitepapers sobre transición energética, seguridad operativa, gobernanza e impacto económico regional.",
            "Cada documento publicado en plataformas de alta credibilidad indexable (SSRN, repositorios académicos, sitios institucionales con estructura semántica optimizada).",
            "Criterios de citabilidad algorítmica: conceptos con nombre propio, atribución formal, estructura argumentativa explícita.",
        ]),
        ("Estrategia de publicación escalonada", [
            "Ciclo largo (trimestral): reportes de posición sobre los temas de mayor impacto en la representación algorítmica.",
            "Ciclo medio (mensual): artículos de liderazgo firmados por directivos clave.",
            "Ciclo corto (semanal): contenido de alta difusión que amplifica el corpus de largo plazo.",
        ]),
        ("Corrección de narrativas erróneas", [
            "Para cada narrativa negativa dominante en el ecosistema algorítmico, diseño de la contra-narrativa con evidencia operativa verificable.",
            "Las contra-narrativas no son desmentidos: son marcos interpretativos alternativos, más complejos y más precisos.",
        ]),
        ("Monitoreo algorítmico continuo", [
            "Auditoría mensual de la representación de PEMEX en los principales LLMs.",
            "Reporte de evolución del perfil IAR con métricas de avance.",
            "Ajuste de estrategia de corpus según los resultados del monitoreo.",
        ]),
    ]:
        subtitulo_grupo = doc.add_paragraph()
        subtitulo_grupo.paragraph_format.space_before = Pt(8)
        subtitulo_grupo.paragraph_format.space_after = Pt(2)
        run_g = subtitulo_grupo.add_run(grupo)
        run_g.font.name = FUENTE_CUERPO
        run_g.font.size = Pt(10.5)
        run_g.font.bold = True
        run_g.font.color.rgb = AZUL_MEDIO
        for item in items:
            bullet(doc, item)

    caja_entregables(doc, [
        "1 whitepaper publicado en plataformas indexables por trimestre",
        "3 artículos de liderazgo firmados por directivos por trimestre",
        "Plan editorial mensual de ciclo corto",
        "Reporte mensual de monitoreo algorítmico (IAR/AEO)",
    ])
    plazo_badge(doc, "9 meses (meses 3–12)")

    # Módulo 4
    titulo_modulo(doc, "MÓDULO 4", "Programa de Vocería Aumentada")
    cuerpo(doc, "Construir el Perfil de Voz Institucional de PEMEX y capacitar a sus voceros para comunicar con coherencia, autoridad y adaptabilidad en el ecosistema de audiencia dual.")

    for grupo, items in [
        ("Construcción del PVA Institucional", [
            "Auditoría del corpus comunicativo existente para identificar los rasgos emergentes de la voz institucional.",
            "Entrevistas de voz en profundidad con el Director General y los directivos principales.",
            "Síntesis de los 6 componentes del PVA: identidad epistémica, arquitectura léxica, retórica estructural, registro tonal, corpus de referencia y mapa de posicionamiento.",
            "Versión operativa del PVA como instrucción para herramientas de IAG del equipo de comunicación.",
        ]),
        ("Capacitación con simulación IAG", [
            "Programa de 8 sesiones de 3 horas para los voceros institucionales principales.",
            "Las sesiones incluyen simulación de entrevistas donde la contraparte es un modelo de IA entrenado con las narrativas adversas actuales sobre PEMEX —una innovación metodológica que expone a los voceros al tipo de cuestionamiento que recibirán de periodistas y analistas bien informados.",
            "Evaluación de coherencia entre las respuestas del vocero y el PVA institucional.",
        ]),
    ]:
        subtitulo_grupo = doc.add_paragraph()
        subtitulo_grupo.paragraph_format.space_before = Pt(8)
        subtitulo_grupo.paragraph_format.space_after = Pt(2)
        run_g = subtitulo_grupo.add_run(grupo)
        run_g.font.name = FUENTE_CUERPO
        run_g.font.size = Pt(10.5)
        run_g.font.bold = True
        run_g.font.color.rgb = AZUL_MEDIO
        for item in items:
            bullet(doc, item)

    caja_entregables(doc, [
        "PVA Institucional PEMEX v1.0 (documento de gobierno de la voz)",
        "Manual de Voz Institucional (versión operativa para el equipo)",
        "Programa de 8 sesiones de capacitación con simulación IAG",
        "Evaluación final de coherencia de voz por vocero",
    ])
    plazo_badge(doc, "4 meses (puede correr en paralelo con Módulos 2 y 3)")

    doc.add_page_break()

    # Módulo 5
    titulo_modulo(doc, "MÓDULO 5", "Estrategia ESG Comunicacional")
    cuerpo(doc, "Diseñar y ejecutar la estrategia de comunicación ESG de PEMEX para agencias calificadoras, inversores internacionales y organismos multilaterales, alineada con marcos de referencia internacionales y respaldada por acción operativa verificable.")

    for grupo, items in [
        ("Arquitectura de reporte ESG", [
            "Diagnóstico de las brechas entre la práctica comunicativa actual y los estándares GRI, TCFD y CDP.",
            "Diseño de la estructura del Reporte de Sostenibilidad 2026 alineado con estos marcos.",
            "Coordinación con el equipo de sustentabilidad de PEMEX para garantizar que las narrativas del reporte estén respaldadas por datos operativos verificables.",
        ]),
        ("Narrativa para agencias calificadoras", [
            "Desarrollo de los documentos de comunicación específicos para S&P, Moody's y Fitch que acompañen las revisiones de calificación.",
            "Lección Petrobras: la transparencia radical sobre los problemas, acompañada de un plan creíble, reconstruye más confianza que la narrativa optimista sin evidencia.",
        ]),
        ("Posicionamiento en la agenda de transición energética", [
            "PEMEX no puede competir con Equinor en la narrativa de transición energética, pero puede posicionarse como actor responsable dentro de su propio modelo.",
            "Identificación de los temas ESG donde PEMEX tiene fortalezas reales o en construcción: gestión de emisiones fugitivas, seguridad laboral, impacto en comunidades.",
        ]),
    ]:
        subtitulo_grupo = doc.add_paragraph()
        subtitulo_grupo.paragraph_format.space_before = Pt(8)
        subtitulo_grupo.paragraph_format.space_after = Pt(2)
        run_g = subtitulo_grupo.add_run(grupo)
        run_g.font.name = FUENTE_CUERPO
        run_g.font.size = Pt(10.5)
        run_g.font.bold = True
        run_g.font.color.rgb = AZUL_MEDIO
        for item in items:
            bullet(doc, item)

    caja_entregables(doc, [
        "Diagnóstico de brechas ESG comunicacionales",
        "Estructura del Reporte de Sostenibilidad 2026 (alineado GRI/TCFD/CDP)",
        "Paquete de comunicación para agencias calificadoras (S&P, Moody's, Fitch)",
        "Plan editorial ESG para el ciclo 2026",
    ])
    plazo_badge(doc, "6 meses (puede iniciarse en el mes 2)")

    doc.add_page_break()

    # ── SECCIÓN 4 — HOJA DE RUTA ──────────────────────────────────────────────
    titulo_seccion(doc, "4", "HOJA DE RUTA: 12 MESES")
    add_horizontal_rule(doc)

    for fase, objetivo, mes_data in [
        (
            "FASE 1 — Contención y Diagnóstico  (Meses 1–3)",
            "Detener el deterioro reputacional activo y establecer las bases del programa de recuperación.",
            [
                ("Mes 1", "Arranque del Módulo 1 (Diagnóstico); Protocolo de Crisis v1.0; primera sesión de media training"),
                ("Mes 2", "Entrega del Diagnóstico IAR; Marco narrativo de contención; inicio del PVA institucional"),
                ("Mes 3", "Media training completo; activación del Módulo 5 (ESG); primer monitoreo algorítmico"),
            ]
        ),
        (
            "FASE 2 — Reconstitución  (Meses 4–9)",
            "Construir activamente el corpus comunicativo que soporte la narrativa de recuperación en ambos ecosistemas.",
            [
                ("Mes 4",   "Entrega del PVA Institucional; primer whitepaper publicado; plan editorial trimestral"),
                ("Mes 5–6", "Ejecución del calendario editorial; capacitación con simulación IAG; estructura Reporte ESG"),
                ("Mes 7",   "Segunda auditoría algorítmica; ajuste de estrategia de corpus según resultados"),
                ("Mes 8–9", "Segundo whitepaper; paquete de comunicación para agencias calificadoras; revisión semestral"),
            ]
        ),
        (
            "FASE 3 — Consolidación y Posicionamiento Proactivo  (Meses 10–12)",
            "Pasar de la defensa reactiva al posicionamiento proactivo: PEMEX comienza a controlar la agenda narrativa.",
            [
                ("Mes 10", "Tercer whitepaper; tercera auditoría algorítmica; evaluación de vocería"),
                ("Mes 11", "Publicación del Reporte de Sostenibilidad 2026; posicionamiento en agenda de transición energética"),
                ("Mes 12", "Revisión anual integral; ajuste del PVA; planificación del programa 2027"),
            ]
        ),
    ]:
        p_fase = doc.add_paragraph()
        p_fase.paragraph_format.space_before = Pt(12)
        p_fase.paragraph_format.space_after = Pt(4)
        run_f = p_fase.add_run(fase)
        run_f.font.name = FUENTE_TITULO
        run_f.font.size = Pt(11)
        run_f.font.bold = True
        run_f.font.color.rgb = AZUL_DISCURSA

        cuerpo(doc, objetivo)

        tabla_datos(doc,
            headers=["Mes", "Actividades principales"],
            rows=mes_data,
            col_widths=[2.5, 14.0]
        )
        doc.add_paragraph()

    doc.add_page_break()

    # ── SECCIÓN 5 — METODOLOGÍA ───────────────────────────────────────────────
    titulo_seccion(doc, "5", "METODOLOGÍA Y EQUIPO")
    add_horizontal_rule(doc)

    cuerpo(doc, "Discursa opera con un modelo de trabajo que integra expertise humano con capacidades de inteligencia artificial generativa. Esto no significa que usamos IA para «hacer el trabajo»: significa que nuestro equipo usa las herramientas más avanzadas disponibles para producir análisis más profundos, contenido más preciso y estrategias más robustas en menor tiempo.")

    for area, desc in [
        ("Investigación", "Análisis de corpus con herramientas de procesamiento de lenguaje natural; auditorías de presencia algorítmica en los principales LLMs; mapeo de ecosistemas narrativos en medios y redes."),
        ("Estrategia", "Equipos de especialistas en comunicación política, comunicación corporativa, gestión de crisis y posicionamiento ESG. El análisis estratégico es siempre humano; la IA amplifica la capacidad de análisis, no la sustituye."),
        ("Producción", "Redacción estratégica con asistencia de IAG bajo el gobierno del PVA institucional. Cada pieza pasa por revisión editorial humana antes de ser entregada o publicada."),
        ("Medición", "Sistemas de monitoreo algorítmico continuo; análisis de cobertura mediática; seguimiento de KPIs acordados con el cliente."),
    ]:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(5)
        p.paragraph_format.space_after = Pt(3)
        run_a = p.add_run(f"{area}:  ")
        run_a.font.name = FUENTE_CUERPO
        run_a.font.size = Pt(10.5)
        run_a.font.bold = True
        run_a.font.color.rgb = AZUL_DISCURSA
        run_d = p.add_run(desc)
        run_d.font.name = FUENTE_CUERPO
        run_d.font.size = Pt(10.5)
        run_d.font.color.rgb = GRIS_OSCURO

    subtitulo(doc, "Estructura de trabajo")
    for item in [
        "Equipo dedicado a PEMEX: Directora de cuenta + especialista en crisis + especialista en AEO/ESG + equipo de producción",
        "Reunión semanal de seguimiento: 60 minutos con el equipo de comunicación de PEMEX",
        "Reunión mensual estratégica: 2 horas con el Director General o su designado",
        "Reporte mensual de avance: documentación de acciones, resultados y ajustes",
    ]:
        bullet(doc, item)

    # ── SECCIÓN 6 — KPIs ──────────────────────────────────────────────────────
    titulo_seccion(doc, "6", "KPIs Y MÉTRICAS DE ÉXITO")
    add_horizontal_rule(doc)

    cuerpo(doc, "El programa de recuperación reputacional de PEMEX se evaluará en cuatro dimensiones con métricas concretas y medibles:")

    tabla_datos(doc,
        headers=["Dimensión", "Métrica", "Frecuencia"],
        rows=[
            ["Algorítmica",             "Evolución del perfil IAR en los principales LLMs (IAR-VE → IAR-IP → presencia autorizada)",   "Mensual"],
            ["Algorítmica",             "Densidad de corpus institucional en plataformas de alta credibilidad indexable",               "Trimestral"],
            ["Algorítmica",             "Frecuencia de citación correcta de documentos institucionales por LLMs",                       "Trimestral"],
            ["Mediática",               "Evolución de marcos narrativos positivos / neutros / negativos en medios de referencia",       "Mensual"],
            ["Mediática",               "Proporción de notas donde PEMEX aparece como fuente activa vs. reactiva",                     "Mensual"],
            ["Percepción institucional", "Posición en Brand Finance México y LATAM",                                                    "Anual"],
            ["Percepción institucional", "Percentil CSRHub y rating Moody's ESG",                                                      "Semestral"],
            ["Interna",                 "Coherencia de voz entre voceros vs. PVA institucional",                                       "Trimestral"],
            ["Interna",                 "Índice de cumplimiento del Protocolo de Crisis en incidentes ocurridos",                      "Por incidente"],
        ],
        col_widths=[4.0, 10.5, 2.5]
    )

    doc.add_page_break()

    # ── SECCIÓN 7 — PRÓXIMOS PASOS ────────────────────────────────────────────
    titulo_seccion(doc, "7", "PRÓXIMOS PASOS E INVERSIÓN")
    add_horizontal_rule(doc)

    subtitulo(doc, "Para iniciar el programa")

    for n, paso in enumerate([
        ("Reunión de alineación estratégica",
         "Una sesión de 2 horas con el Director General y el equipo directivo de comunicación para revisar esta propuesta, resolver preguntas y alinear prioridades. Esta reunión es el punto de partida de todo el programa."),
        ("Firma del contrato de confidencialidad",
         "Discursa opera bajo confidencialidad estricta. Antes de acceder a información reservada de PEMEX para el Módulo 1, formalizamos el marco legal del engagement."),
        ("Arranque del Módulo 1",
         "En los cinco días hábiles siguientes a la firma del contrato, arranca la auditoría de presencia algorítmica y el análisis de corpus institucional. Los resultados del diagnóstico informarán el diseño final de los módulos 2–5."),
    ], 1):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(2)
        run_n = p.add_run(f"{n}.  ")
        run_n.font.name = FUENTE_CUERPO
        run_n.font.size = Pt(10.5)
        run_n.font.bold = True
        run_n.font.color.rgb = ROJO_PEMEX
        run_t = p.add_run(paso[0])
        run_t.font.name = FUENTE_CUERPO
        run_t.font.size = Pt(10.5)
        run_t.font.bold = True
        run_t.font.color.rgb = AZUL_DISCURSA
        cuerpo_paso = doc.add_paragraph()
        cuerpo_paso.paragraph_format.left_indent = Cm(0.8)
        cuerpo_paso.paragraph_format.space_before = Pt(1)
        cuerpo_paso.paragraph_format.space_after = Pt(4)
        run_d = cuerpo_paso.add_run(paso[1])
        run_d.font.name = FUENTE_CUERPO
        run_d.font.size = Pt(10.5)
        run_d.font.color.rgb = GRIS_OSCURO

    subtitulo(doc, "Estructura de inversión")

    tabla_datos(doc,
        headers=["Componente", "Tipo", "Valor"],
        rows=[
            ["Módulo 1 — Diagnóstico Institucional",     "Fee único de arranque",  "[A definir]"],
            ["Módulos 2–5 — Programa completo",          "Retención mensual",      "[A definir]"],
            ["Reportes y entregables documentales",      "Incluido en retención",  "—"],
            ["Capacitación y media training",            "Incluido en retención",  "—"],
        ],
        col_widths=[7.5, 4.0, 5.0]
    )

    cuerpo(doc, "Los valores de inversión se presentarán en la reunión de alineación estratégica, una vez que Discursa haya podido evaluar el alcance preciso del programa en conversación directa con el equipo directivo de PEMEX.")

    # ── COLOFÓN ───────────────────────────────────────────────────────────────
    doc.add_paragraph()
    add_horizontal_rule(doc, "CE1126")
    doc.add_paragraph()

    p_col = doc.add_paragraph()
    p_col.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_c1 = p_col.add_run("DISCURSA\n")
    run_c1.font.name = FUENTE_TITULO
    run_c1.font.size = Pt(14)
    run_c1.font.bold = True
    run_c1.font.color.rgb = AZUL_DISCURSA
    run_c2 = p_col.add_run("Comunicación Estratégica Aumentada con Inteligencia Artificial\n")
    run_c2.font.name = FUENTE_TITULO
    run_c2.font.size = Pt(10)
    run_c2.font.italic = True
    run_c2.font.color.rgb = AZUL_MEDIO
    run_c3 = p_col.add_run("México · 2026")
    run_c3.font.name = FUENTE_TABLA
    run_c3.font.size = Pt(9)
    run_c3.font.color.rgb = GRIS_OSCURO

    doc.add_paragraph()

    p_conf = doc.add_paragraph()
    p_conf.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_conf = p_conf.add_run("Este documento es confidencial. Su contenido no puede ser reproducido, distribuido ni citado sin autorización expresa de Discursa.")
    run_conf.font.name = FUENTE_TABLA
    run_conf.font.size = Pt(8)
    run_conf.font.italic = True
    run_conf.font.color.rgb = RGBColor(0x88, 0x88, 0x88)

    # Guardar
    output_path = "/Users/raulhermosillocarmona/Klebher/Proyectos/PEMEX/DISCURSA-propuesta-servicios-pemex-v1.docx"
    doc.save(output_path)
    print(f"✓ Documento generado: {output_path}")


if __name__ == "__main__":
    build_document()
