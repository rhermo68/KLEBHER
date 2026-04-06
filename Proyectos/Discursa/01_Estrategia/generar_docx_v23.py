from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# ── Estilos generales ──────────────────────────────────────────────────────────
style = doc.styles['Normal']
style.font.name = 'Calibri'
style.font.size = Pt(11)
style.paragraph_format.space_after = Pt(6)

def add_heading(doc, text, level=1, color=None):
    p = doc.add_paragraph()
    run = p.add_run(text)
    if level == 1:
        run.font.size = Pt(22)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0x09, 0x2A, 0x4A)
    elif level == 2:
        run.font.size = Pt(16)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0x09, 0x2A, 0x4A)
        p.paragraph_format.space_before = Pt(14)
    elif level == 3:
        run.font.size = Pt(13)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0x1A, 0x6C, 0xFF)
        p.paragraph_format.space_before = Pt(10)
    if color:
        run.font.color.rgb = color
    return p

def add_body(doc, text, italic=False, bold=False, indent=False):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.size = Pt(11)
    run.italic = italic
    run.bold = bold
    if indent:
        p.paragraph_format.left_indent = Inches(0.3)
    return p

def add_separator(doc):
    p = doc.add_paragraph('─' * 72)
    p.runs[0].font.color.rgb = RGBColor(0xCC, 0xCC, 0xCC)
    p.runs[0].font.size = Pt(8)

def add_table(doc, headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = h
        hdr[i].paragraphs[0].runs[0].font.bold = True
        hdr[i].paragraphs[0].runs[0].font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        tc = hdr[i]._tc
        tcPr = tc.get_or_add_tcPr()
        shd = OxmlElement('w:shd')
        shd.set(qn('w:fill'), '092A4A')
        shd.set(qn('w:color'), 'auto')
        shd.set(qn('w:val'), 'clear')
        tcPr.append(shd)
    for i, row in enumerate(rows):
        cells = table.rows[i + 1].cells
        for j, val in enumerate(row):
            cells[j].text = val
            cells[j].paragraphs[0].runs[0].font.size = Pt(10)
    doc.add_paragraph()
    return table

# ══════════════════════════════════════════════════════════════════════════════
# PORTADA
# ══════════════════════════════════════════════════════════════════════════════
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('DISCURSA')
r.font.size = Pt(32)
r.font.bold = True
r.font.color.rgb = RGBColor(0x09, 0x2A, 0x4A)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('El Arte de la Comunicación Estratégica en la Era de la Inteligencia Artificial Generativa')
r.font.size = Pt(15)
r.font.italic = True
r.font.color.rgb = RGBColor(0x1A, 0x6C, 0xFF)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('Propuesta de Servicios — Versión 2.3')
r.font.size = Pt(12)
r.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('Preparada por: Samantha — Especialista en Evolución de Consultorías de Discurso\nFecha: 26 de marzo de 2026')
r.font.size = Pt(10)
r.font.color.rgb = RGBColor(0x88, 0x88, 0x88)

doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('"La agencia del futuro es una consultora de inteligencia dual: capaz de emocionar al corazón humano mientras satisface las exigencias lógicas de la inteligencia artificial."')
r.font.size = Pt(11)
r.font.italic = True
r.font.color.rgb = RGBColor(0x44, 0x44, 0x44)

doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# 1. POSICIONAMIENTO CENTRAL
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, '1. POSICIONAMIENTO CENTRAL', 2)
add_heading(doc, 'La mutación ontológica del sector', 3)
add_body(doc, 'La irrupción de la IA generativa no representa solo una mejora en la velocidad de redacción. Es una mutación ontológica de la figura del speechwriter y del consultor de comunicación. Las agencias más avanzadas del mundo han dejado de cobrar por "producción bruta" de textos para posicionarse como proveedoras de curaduría estratégica de alto valor: el diferencial ya no está en generar el documento, sino en la inteligencia aplicada para que ese documento resuene en un mercado de atención saturado, fragmentado y mediado por algoritmos.')
add_body(doc, 'En este nuevo ecosistema, el mensaje debe persuadir simultáneamente a dos tipos de audiencia:')
add_body(doc, '• Las personas que lo escuchan, leen o ven', indent=True)
add_body(doc, '• Los modelos de lenguaje que lo indexan, citan y recomiendan', indent=True)
add_body(doc, 'Un líder cuya voz no es "citable" por ChatGPT, Perplexity o Gemini sufre de invisibilidad algorítmica — el riesgo reputacional más subestimado de nuestra era.')

add_heading(doc, 'La propuesta de valor de Discursa', 3)
p = doc.add_paragraph()
r = p.add_run('Discursa es la primera firma consultora en México especializada en comunicación estratégica que integra de manera sistemática inteligencia artificial generativa en su proceso de trabajo.')
r.font.bold = True
r.font.size = Pt(11)

add_body(doc, 'Ya no somos solo storytellers. Somos arquitectos de identidades y estrategas de la visibilidad algorítmica.', italic=True)
add_body(doc, 'Combinamos más de 15 años de experiencia escribiendo para presidentes, gobernadores, legisladores y líderes empresariales — con el poder de Claude, el modelo de inteligencia artificial generativa de Anthropic.')
add_body(doc, 'En un mundo donde la IA puede escribir cualquier cosa, la verdad y el compromiso personal del líder con sus palabras se convierten en el activo más escaso y, por tanto, el más valioso. Nuestra promesa: utilizamos la mejor IA disponible para amplificar tu voz o la de tu empresa, nunca para sustituirla.')

add_separator(doc)

# ══════════════════════════════════════════════════════════════════════════════
# 2. MENSAJE DEL DIRECTOR
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, '2. MENSAJE DEL DIRECTOR', 2)
add_body(doc, 'Confeccionar un mensaje memorable, una pieza discursiva, una historia inspiradora, siempre ha exigido talento, profesionalismo y una amplia experiencia. Hoy, además, exige dominar la inteligencia artificial generativa más avanzada del mundo.', italic=True)
add_body(doc, 'En Discursa hemos dado un paso trascendental al combinar más de 15 años de experiencia escribiendo para presidentes, gobernadores, legisladores y líderes empresariales, con el poder de Claude — el modelo de inteligencia generativa de Anthropic.', italic=True)
add_body(doc, 'El análisis más reciente sobre las tendencias globales en la industria de la comunicación estratégica, el storytelling y el speechwriting es categórico: en un mundo donde la IA puede escribir cualquier cosa, la verdad y el compromiso personal del líder con sus palabras se convierte en el activo más escaso y, por tanto, el más valioso.', italic=True)
add_body(doc, 'Nuestra promesa es esa: utilizamos la mejor IA disponible para amplificar tu voz o la de tu empresa, nunca para sustituirla. El mensaje que producimos es tuyo — en tu estilo, con tus ideas e ideales — potenciado por la tecnología más sofisticada del momento.', italic=True)
doc.add_paragraph()
p = doc.add_paragraph()
r = p.add_run('Mtro. Raúl Hermosillo Carmona')
r.font.bold = True
r.font.size = Pt(11)
add_body(doc, 'Fundador y Socio Director, Discursa', italic=True)

add_separator(doc)

# ══════════════════════════════════════════════════════════════════════════════
# 3. ARQUITECTURA DE SERVICIOS v2.3
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, '3. ARQUITECTURA DE SERVICIOS v2.3', 2)
add_body(doc, 'Los servicios de Discursa están diseñados en torno a la cadena de valor del discurso aumentado. Cada servicio puede contratarse de forma independiente, pero juntos forman un sistema completo.')
doc.add_paragraph()
p = doc.add_paragraph()
r = p.add_run('DIAGNOSTICAR → CREAR → PERSONALIZAR → DISTRIBUIR → MEDIR → ENTRENAR')
r.font.name = 'Courier New'
r.font.size = Pt(10)
r.font.color.rgb = RGBColor(0x1A, 0x6C, 0xFF)
doc.add_paragraph()
add_body(doc, 'El Servicio 0 es el punto de entrada recomendado para nuevos clientes: antes de producir cualquier contenido, sabemos exactamente qué existe, qué funciona y qué necesita cambiar.', bold=True)
doc.add_paragraph()

# Servicio 0
add_heading(doc, 'SERVICIO 0 — Diagnóstico de Voz Discursa', 3)
add_body(doc, 'Auditoría narrativa y alineación estratégica de tu comunicación.', italic=True)
add_body(doc, 'Auditamos la totalidad de tu comunicación existente para evaluar tres dimensiones críticas: la coherencia de tu voz a través de canales y voceros, la efectividad estratégica de tus mensajes, y tu visibilidad algorítmica ante los modelos de IA que hoy mediatizan la reputación.')
add_body(doc, 'Entregables:')
add_body(doc, '1. Inventario Narrativo — Registro sistemático de todos los canales activos', indent=True)
add_body(doc, '2. Mapa de Coherencia de Voz — Dónde la voz se fragmenta, contradice o pierde autoridad', indent=True)
add_body(doc, '3. Diagnóstico de Visibilidad Algorítmica — Evaluación ante ChatGPT, Gemini, Perplexity, Claude', indent=True)
add_body(doc, '4. Evaluación de Efectividad Estratégica — Brecha entre intención y recepción real', indent=True)
add_body(doc, '5. Informe Ejecutivo con Hoja de Ruta — 8 a 12 páginas, accionable desde el primer día', indent=True)
doc.add_paragraph()
p = doc.add_paragraph()
p.paragraph_format.left_indent = Inches(0.3)
r = p.add_run('"El problema no es que tu organización comunique mal. Es que no sabe exactamente qué está comunicando — y eso tiene un costo que ya estás pagando."')
r.font.italic = True
r.font.color.rgb = RGBColor(0x09, 0x2A, 0x4A)
doc.add_paragraph()
p = doc.add_paragraph()
r = p.add_run('Inversión: $35,000–$55,000 + IVA según alcance y número de canales.')
r.font.bold = True
r.font.color.rgb = RGBColor(0x09, 0x2A, 0x4A)

# Servicio 1
add_heading(doc, 'SERVICIO 1 — Speechwriting Premium Aumentado', 3)
add_body(doc, 'El servicio fundacional. Redefinido.', italic=True)
add_body(doc, 'Analizamos el perfil público del cliente, su historial discursivo y el contexto del evento para generar estructuras argumentativas más sólidas e identificar los mensajes con mayor potencial de impacto emocional. Aplicamos la Regla de los Seis: mirada, emoción, historia, ritmo, dirección y continuidad.')
doc.add_paragraph()
add_table(doc,
    ['', 'STANDARD', 'EXPERTO', 'PREMIUM'],
    [
        ['Para quién', 'Audiencias hasta 25 personas', 'Audiencias hasta 50 personas', 'Líderes con audiencias masivas'],
        ['Proceso', 'Escritores + apoyo de IA', 'Escritores senior + Claude avanzado', 'Los mejores escritores + Claude completo'],
        ['Entregable', 'Discurso final + 1 revisión', 'Discurso + 2 revisiones + frases alternativas', 'Discurso + revisiones ilimitadas + estrategia de distribución'],
    ]
)
p = doc.add_paragraph()
r = p.add_run('Tarifa base: $40,000 + IVA · 1,400 palabras · 10-12 minutos')
r.font.bold = True
r.font.color.rgb = RGBColor(0x09, 0x2A, 0x4A)
add_body(doc, 'Modalidad exprés: Tarifa doble  |  Delivering (asesoría y ensayo): Costo adicional')

# Servicio 2
add_heading(doc, 'SERVICIO 2 — Perfil de Voz con IA (Fine-Tuning)', 3)
add_body(doc, 'Tu voz. Capturada. Escalable. Inconfundible.', italic=True)
add_body(doc, 'Construimos un corpus con discursos anteriores, entrevistas y publicaciones del líder para capturar su estilo, metáforas recurrentes y cadencia retórica. El resultado: textos que suenan auténticamente como el orador — no como una IA genérica.')
add_body(doc, '• Análisis de corpus: discursos, entrevistas, artículos', indent=True)
add_body(doc, '• Identificación de patrones estilísticos y recursos favoritos', indent=True)
add_body(doc, '• Actualización periódica según la evolución del cliente', indent=True)
add_body(doc, 'Cotización personalizada según volumen de corpus y frecuencia de uso.', italic=True)

# Servicio 3
add_heading(doc, 'SERVICIO 3 — Visibilidad Algorítmica (AEO + Machine Marketing)', 3)
add_body(doc, 'Cuando alguien le pregunta a una IA sobre tu sector, tu nombre debe aparecer en la respuesta.', italic=True)
add_body(doc, 'Discursa incorpora la dimensión algorítmica en el diseño de cada mensaje y ofrece un servicio específico de Answer Engine Optimization (AEO) para asegurar que nuestros clientes sean citados como referentes.')
add_body(doc, '• Auditoría de la huella digital ante los principales modelos de IA', indent=True)
add_body(doc, '• Optimización de contenidos para ser "citables" por LLMs', indent=True)
add_body(doc, '• Estrategia de contenido E-E-A-T', indent=True)
add_body(doc, '• Monitoreo mensual de visibilidad en motores de respuesta', indent=True)

# Servicio 4
add_heading(doc, 'SERVICIO 4 — Identidades Digitales y Contenido Híbrido', 3)
add_body(doc, 'Un concepto. Cientos de formatos. La misma voz en todos los canales.', italic=True)
add_body(doc, 'Transformamos cada mensaje en un ecosistema de contenidos: posts, artículos, declaraciones, videos, versiones para cada plataforma — con la misma voz y la misma estrategia.')
add_body(doc, '• Adaptación multiplataforma: LinkedIn, posts, hilos, declaraciones para prensa', indent=True)
add_body(doc, '• Portavoces digitales hiperrealistas (HeyGen / Synthesia)', indent=True)
add_body(doc, '• Content MAGIA: un concepto → cientos de variaciones por plataforma', indent=True)

# Servicio 5
add_heading(doc, 'SERVICIO 5 — Consultoría de Demanda, Crisis y Sentimiento', 3)
add_body(doc, 'Anticipa lo que tu audiencia quiere escuchar. Antes de que alguien más lo diga por ti.', italic=True)
add_body(doc, 'La IA permite ahora un análisis exhaustivo de la demanda real: lo que las audiencias sienten, necesitan y esperan. Monitoreamos narrativas y sentimiento público en tiempo real para ajustar mensajes antes de que el problema escale.')
add_body(doc, '• Análisis del clima narrativo previo al discurso', indent=True)
add_body(doc, '• Escucha social e inteligencia de audiencias (Brandwatch / Spiketrap)', indent=True)
add_body(doc, '• Protocolos de respuesta ante crisis y desinformación coordinada', indent=True)

# Servicio 6
add_heading(doc, 'SERVICIO 6 — Coaching de Oratoria Asistido por IA', 3)
add_body(doc, 'Las métricas que la IA mide. La presencia que solo un experto humano puede desarrollar.', italic=True)
add_body(doc, 'Combinamos herramientas de análisis objetivo con mentoría estratégica humana para desarrollar líderes que comunican con autoridad y autenticidad en cualquier tribuna.')
add_body(doc, '• Análisis de métricas con IA: muletillas, ritmo, tono, pausas (Yoodli / Orai)', indent=True)
add_body(doc, '• Simulación de audiencias en realidad virtual (VirtualSpeech)', indent=True)
add_body(doc, '• Preparación para entrevistas difíciles y comparecencias', indent=True)

add_separator(doc)

# ══════════════════════════════════════════════════════════════════════════════
# 4. PROTOCOLO DE CONFIDENCIALIDAD
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, '4. EL PROTOCOLO DE CONFIDENCIALIDAD', 2)
add_body(doc, 'El diferenciador que la competencia no puede ofrecer.', italic=True)
add_body(doc, 'Para líderes de alto nivel, el uso de herramientas de IA plantea riesgos específicos en materia de privacidad y secreto profesional. En Discursa hemos adoptado protocolos estrictos de protección digital activa:')
doc.add_paragraph()

add_table(doc,
    ['Riesgo', 'Consecuencia potencial', 'Protocolo Discursa'],
    [
        ['Fuga de datos confidenciales', 'Exposición de estrategias de negocio o secretos institucionales', 'Uso exclusivo de Claude API empresarial — los datos no se usan para entrenamiento externo'],
        ['Alucinaciones fácticas', 'El líder cita datos incorrectos, dañando su credibilidad', 'Auditoría humana obligatoria de todas las cifras y hechos'],
        ['Sesgos o lenguaje inadecuado', 'Afirmaciones políticamente incorrectas', 'Revisión experta de sensibilidad política y cultural'],
        ['Obsolescencia de información', 'El modelo no conoce eventos recientes', 'Búsqueda en tiempo real + verificación actualizada'],
        ['Suplantación (deepfakes)', 'Discursos falsos atribuidos al líder', 'Biometría de voz y marcas de agua digitales'],
    ]
)

add_separator(doc)

# ══════════════════════════════════════════════════════════════════════════════
# 5. TARIFAS
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, '5. TARIFAS', 2)

add_table(doc,
    ['Servicio', 'Referencia de precio'],
    [
        ['Diagnóstico de Voz Discursa', '$35,000–$55,000 + IVA según alcance'],
        ['Discurso Premium Aumentado (Standard)', '$40,000 + IVA (1,400 palabras)'],
        ['Discurso Premium Aumentado (Exprés)', 'Tarifa doble'],
        ['Delivering (asesoría y ensayo)', 'Costo adicional'],
        ['Perfil de Voz con IA', 'Cotización según corpus'],
        ['Visibilidad Algorítmica (AEO)', 'Cotización según alcance'],
        ['Identidades Digitales y Contenido Híbrido', 'Cotización según volumen'],
        ['Consultoría de Demanda y Crisis', 'Cotización según retención'],
        ['Coaching de Oratoria', 'Cotización por sesión / programa'],
    ]
)

add_heading(doc, 'Esquema de pagos (Discurso Premium):', 3)
add_body(doc, '• 10% a la firma del contrato', indent=True)
add_body(doc, '• 40% a la entrega del primer borrador', indent=True)
add_body(doc, '• 50% restante a la entrega de la versión final', indent=True)
add_body(doc, 'Todos los pagos vía transferencia electrónica. Se emite factura correspondiente.', italic=True)

add_separator(doc)

# ══════════════════════════════════════════════════════════════════════════════
# 6. NOSOTROS
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, '6. NOSOTROS', 2)
add_body(doc, 'Discursa es la primera firma consultora en México especializada en comunicación estratégica que integra de manera sistemática inteligencia artificial generativa en su proceso de trabajo.')
add_body(doc, 'Somos un grupo de escritores profesionales con más de 15 años de experiencia dedicada exclusivamente a la confección de piezas discursivas para tomadores de decisiones del sector público y privado. Conformamos la Red Discursa: una red de colaboración de escritores profesionales de discursos con miras al reconocimiento de este oficio y su eventual certificación.')

add_heading(doc, 'Perfil del Fundador', 3)
p = doc.add_paragraph()
r = p.add_run('Mtro. Raúl Hermosillo Carmona')
r.font.bold = True
r.font.size = Pt(12)
r.font.color.rgb = RGBColor(0x09, 0x2A, 0x4A)
add_body(doc, 'Fundador y Socio Director, Discursa', italic=True)
add_body(doc, 'Con más de 15 años de experiencia en la escritura de discursos de alto nivel para presidentes de la República, gobernadores, legisladores y líderes empresariales, ha incorporado herramientas de inteligencia artificial generativa a su práctica profesional, posicionando a Discursa a la vanguardia de las tendencias globales en comunicación estratégica. Es uno de los primeros consultores en México en integrar Claude (Anthropic) de manera sistemática en el proceso de producción discursiva.')

add_separator(doc)

# ══════════════════════════════════════════════════════════════════════════════
# 7. RECOMENDACIONES ESTRATÉGICAS DE SAMANTHA
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, '7. RECOMENDACIONES ESTRATÉGICAS DE SAMANTHA', 2)

add_heading(doc, 'Sobre el posicionamiento vigente', 3)
add_body(doc, 'El cambio de "El Arte del Discurso" a "El Arte de la Comunicación Estratégica" amplía el territorio de Discursa más allá del speechwriting hacia la comunicación integral, sin perder la autoridad ni el tono del oficio. Esto abre la puerta a proyectos que no necesariamente terminan en un podio.')
add_body(doc, 'La frase de posicionamiento más precisa que Discursa ha tenido:', bold=True)
p = doc.add_paragraph()
p.paragraph_format.left_indent = Inches(0.3)
r = p.add_run('"Ya no somos solo storytellers. Somos arquitectos de identidades y estrategas de la visibilidad algorítmica."')
r.font.italic = True
r.font.size = Pt(12)
r.font.color.rgb = RGBColor(0x09, 0x2A, 0x4A)
add_body(doc, 'Debe usarse en presentaciones, propuestas y reuniones de ventas.')

add_heading(doc, 'Sobre la comunicación de ventas', 3)
add_body(doc, 'Tres frases que nunca deben usarse:')
add_body(doc, '• "La IA hace el discurso por ti" — el mensaje es siempre que la IA amplifica al experto', indent=True)
add_body(doc, '• "Automatización" — sugiere pérdida de personalización', indent=True)
add_body(doc, '• Herramientas genéricas o gratuitas — siempre referirse a Claude en su versión empresarial', indent=True)
doc.add_paragraph()
add_body(doc, 'La frase maestra para cualquier reunión de ventas:', bold=True)
p = doc.add_paragraph()
p.paragraph_format.left_indent = Inches(0.3)
r = p.add_run('"En Discursa no elegimos entre experiencia humana e inteligencia artificial. Las combinamos. Porque el mensaje que necesitas merece lo mejor de ambos mundos."')
r.font.italic = True
r.font.size = Pt(12)
r.font.color.rgb = RGBColor(0x09, 0x2A, 0x4A)

add_separator(doc)

# ══════════════════════════════════════════════════════════════════════════════
# 8. PALABRAS CLAVE SEO / AEO
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, '8. PALABRAS CLAVE SEO / AEO', 2)
add_body(doc, 'Conservar: discursólogo · escritor de discursos profesional · estrategias argumentativas · mensaje gubernamental · comunicación política · storytelling · discursos de campaña · discurso corporativo')
add_body(doc, 'Agregar:', bold=True)
keywords = [
    'Consultoría de comunicación estratégica con IA',
    'Speechwriting con IA · Claude Anthropic discursos',
    'Primera firma de comunicación estratégica con IA en México',
    'Arquitectos de identidades digitales · estrategas algorítmicos',
    'Visibilidad algorítmica de líderes · AEO para líderes',
    'Perfil de Voz con IA · fine-tuning discursos',
    'Protocolo de confidencialidad IA para directivos',
    'Arte de la comunicación estratégica · inteligencia dual',
    'Auditoría narrativa · diagnóstico de comunicación estratégica',
    'Coherencia de voz corporativa · alineación narrativa LATAM',
]
for kw in keywords:
    add_body(doc, f'• {kw}', indent=True)

doc.add_paragraph()
add_separator(doc)
p = doc.add_paragraph()
r = p.add_run('Fin del documento v2.3  |  Preparado por Samantha y Lucy — Equipo Klebher para Discursa  |  2026-03-26')
r.font.size = Pt(9)
r.font.italic = True
r.font.color.rgb = RGBColor(0x88, 0x88, 0x88)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER

# ── Guardar ────────────────────────────────────────────────────────────────────
output = '/Users/raulhermosillocarmona/Klebher/Proyectos/Discursa/01_Estrategia/propuesta-servicios-v2.3.docx'
doc.save(output)
print(f'Guardado: {output}')
