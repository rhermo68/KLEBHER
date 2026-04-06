from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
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
        run.font.color.rgb = RGBColor(0x09, 0x2A, 0x4A)  # navy
    elif level == 2:
        run.font.size = Pt(16)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0x09, 0x2A, 0x4A)
        p.paragraph_format.space_before = Pt(14)
    elif level == 3:
        run.font.size = Pt(13)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0x1A, 0x6C, 0xFF)  # blue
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

def add_table(doc, headers, rows, col_widths=None):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'
    # Header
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
    # Rows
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
r = p.add_run('El Arte del Discurso en la Era de la Inteligencia Artificial')
r.font.size = Pt(16)
r.font.italic = True
r.font.color.rgb = RGBColor(0x1A, 0x6C, 0xFF)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('Propuesta de Servicios — Versión 2.1')
r.font.size = Pt(12)
r.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('Preparada por: Samantha — Especialista en Evolución de Consultorías de Discurso\nFecha: 25 de marzo de 2026')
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
# DIAGNÓSTICO
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, 'DIAGNÓSTICO: La desconexión que esta versión resuelve', 2)
add_body(doc, 'El sitio web actual de Discursa comunica "comunicación estratégica para gobiernos y corporativos" — un posicionamiento correcto pero genérico, que podría describir a docenas de agencias. Los documentos de investigación revelan una realidad mucho más específica y poderosa:')
doc.add_paragraph()

add_table(doc,
    ['Lo que Discursa ES', 'Lo que el sitio decía'],
    [
        ['La primera firma en México en integrar Claude (Anthropic) sistemáticamente', '"Combinamos inteligencia humana con IA generativa" (genérico)'],
        ['15+ años escribiendo para presidentes, secretarios de estado, gobernadores', 'No mencionado'],
        ['Especialistas en el discurso como forma superior de comunicación política y corporativa', '"Comunicación estratégica para gobiernos y corporativos"'],
        ['Arquitectos de identidades y estrategas de visibilidad algorítmica', 'Mencionado superficialmente'],
        ['Consultora de inteligencia dual', 'No mencionado'],
    ]
)

add_separator(doc)

# ══════════════════════════════════════════════════════════════════════════════
# 1. POSICIONAMIENTO CENTRAL
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, '1. POSICIONAMIENTO CENTRAL', 2)
add_heading(doc, 'La mutación ontológica del sector', 3)
add_body(doc, 'La irrupción de la IA generativa no representa solo una mejora en la velocidad de redacción. Es una mutación ontológica de la figura del speechwriter y del consultor de comunicación. Las agencias más avanzadas del mundo han dejado de cobrar por "producción bruta" de textos para posicionarse como proveedoras de curaduría estratégica de alto valor: el diferencial ya no está en generar el documento, sino en la inteligencia aplicada para que ese documento resuene en un mercado de atención saturado, fragmentado y mediado por algoritmos.')
add_body(doc, 'En este nuevo ecosistema, el mensaje debe persuadir simultáneamente a dos tipos de audiencia:')
add_body(doc, '• Las personas que lo escuchan, leen o ven', indent=True)
add_body(doc, '• Los modelos de lenguaje que lo indexan, citan y recomiendan', indent=True)
add_body(doc, 'Un líder cuya voz no es "citable" por ChatGPT, Perplexity o Gemini sufre de invisibilidad algorítmica — el riesgo reputacional más subestimado de nuestra era, que puede reducir su presencia digital de forma silenciosa e irreversible.')

add_heading(doc, 'La propuesta de valor de Discursa', 3)
p = doc.add_paragraph()
r = p.add_run('Discursa es la primera firma consultora en México especializada en la elaboración de discursos que integra de manera sistemática inteligencia artificial generativa en su proceso de trabajo.')
r.font.bold = True
r.font.size = Pt(11)

add_body(doc, 'Combinamos más de 15 años de experiencia escribiendo discursos para presidentes de la República, secretarios de estado, gobernadores, legisladores y líderes empresariales — con el poder de Claude, el modelo de inteligencia artificial generativa de Anthropic, uno de los más avanzados disponibles en el mercado.')
add_body(doc, 'En un mundo donde la IA puede escribir cualquier cosa, la verdad y el compromiso personal del orador con sus palabras se convierten en el activo más escaso y, por tanto, el más valioso. Nuestra promesa es esa: utilizamos la mejor IA disponible para amplificar tu voz, pero nunca para sustituirla.')

add_separator(doc)

# ══════════════════════════════════════════════════════════════════════════════
# 2. MENSAJE DEL DIRECTOR
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, '2. MENSAJE DEL DIRECTOR', 2)
add_body(doc, 'En Discursa creemos en el poder de las palabras. Sabemos que para convencer y persuadir es necesario conectar emocionalmente con las diferentes audiencias.', italic=True)
add_body(doc, 'Confeccionar una pieza discursiva memorable siempre ha exigido talento, profesionalismo y una amplia experiencia. Hoy, además, exige dominar la inteligencia artificial generativa más avanzada del mundo.', italic=True)
add_body(doc, 'Por eso, en Discursa hemos dado un paso que ninguna otra firma en México ha dado: combinamos más de 15 años de experiencia escribiendo discursos para presidentes de la República, secretarios de estado, gobernadores, legisladores y líderes empresariales, con el poder de Claude —el modelo de inteligencia artificial generativa de Anthropic.', italic=True)
add_body(doc, 'Nuestra promesa es esa: utilizamos la mejor IA disponible para amplificar tu voz, pero nunca para sustituirla. El discurso que producimos es tuyo —en tu estilo, con tus ideas, con tu impronta— potenciado por la tecnología más sofisticada del momento.', italic=True)
doc.add_paragraph()
p = doc.add_paragraph()
r = p.add_run('Mtro. Raúl Hermosillo Carmona')
r.font.bold = True
r.font.size = Pt(11)
add_body(doc, 'Fundador y Socio Director, Discursa', italic=True)
add_body(doc, 'Licenciado en Sociología, UAM. Maestro en Ciencias Políticas, Universidad de Essex, Inglaterra.', italic=True)
add_body(doc, 'Ex Director General Adjunto de Discursos de Presidencia de la República.', italic=True)

add_separator(doc)

# ══════════════════════════════════════════════════════════════════════════════
# 3. ARQUITECTURA DE SERVICIOS v2.1
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, '3. ARQUITECTURA DE SERVICIOS v2.1', 2)
add_body(doc, 'Los seis servicios de Discursa están diseñados en torno a un concepto central: la cadena de valor del discurso aumentado. Cada servicio puede contratarse de forma independiente, pero juntos forman un sistema completo que va desde la creación de la pieza hasta su impacto medible en audiencias humanas y algorítmicas.')
doc.add_paragraph()
p = doc.add_paragraph()
r = p.add_run('CREAR → PERSONALIZAR → DISTRIBUIR → MEDIR → ENTRENAR')
r.font.name = 'Courier New'
r.font.size = Pt(10)
r.font.color.rgb = RGBColor(0x1A, 0x6C, 0xFF)
doc.add_paragraph()

# Servicio 1
add_heading(doc, 'SERVICIO 1 — Speechwriting Premium Aumentado', 3)
add_body(doc, 'El servicio fundacional. Redefinido.', italic=True)
add_body(doc, 'Los discursos memorables comparten características universales: cuentan una historia, defienden ideas con claridad y hacen un llamado a la acción. En Discursa somos expertos en storytelling, mensajes clave, estrategias argumentativas y figuras retóricas. Hoy, todo este trabajo se potencia con Claude.')
add_body(doc, 'Aplicamos la Regla de los Seis en cada entrega: mirada, emoción, historia, ritmo, dirección y continuidad.')
doc.add_paragraph()

add_table(doc,
    ['', 'STANDARD', 'EXPERTO', 'PREMIUM'],
    [
        ['Para quién', 'Audiencias hasta 25 personas', 'Audiencias profesionales hasta 50 personas', 'Líderes con audiencias masivas'],
        ['Proceso', 'Escritores + apoyo de IA', 'Escritores senior + Claude avanzado', 'Los mejores escritores + Claude completo'],
        ['Entregable', 'Discurso final + 1 revisión', 'Discurso final + 2 revisiones + frases alternativas', 'Discurso final + revisiones ilimitadas + estrategia de distribución'],
    ]
)

p = doc.add_paragraph()
r = p.add_run('Tarifa base: $40,000 + IVA (pesos mexicanos) · 1,400 palabras · 10-12 minutos')
r.font.bold = True
r.font.color.rgb = RGBColor(0x09, 0x2A, 0x4A)
add_body(doc, 'Modalidad exprés: Tarifa doble  |  Delivering (asesoría y ensayo): Costo adicional')

# Servicio 2
add_heading(doc, 'SERVICIO 2 — Perfil de Voz con IA (Fine-Tuning)', 3)
add_body(doc, 'Tu voz. Capturada. Escalable. Inconfundible.', italic=True)
add_body(doc, 'Las agencias más avanzadas del mundo construyen perfiles de voz personalizados: un corpus de discursos anteriores, entrevistas y documentos que permite a la IA capturar el estilo, las metáforas recurrentes y la cadencia retórica del líder. En Discursa ofrecemos esto bajo el nombre Perfil de Voz Discursa.')
add_body(doc, '• Análisis de corpus: discursos, entrevistas, artículos', indent=True)
add_body(doc, '• Identificación de patrones estilísticos y recursos favoritos', indent=True)
add_body(doc, '• Calibración del modelo con la voz auténtica del líder', indent=True)
add_body(doc, '• Actualización periódica según la evolución del cliente', indent=True)
add_body(doc, 'Cotización personalizada según volumen de corpus y frecuencia de uso.', italic=True)

# Servicio 3
add_heading(doc, 'SERVICIO 3 — Visibilidad Algorítmica (AEO + Machine Marketing)', 3)
add_body(doc, 'Cuando alguien le pregunta a una IA sobre tu sector, tu nombre debe aparecer en la respuesta.', italic=True)
add_body(doc, 'El "internet del clic" ha muerto. Los usuarios ya no buscan en Google: conversan con ChatGPT, Gemini, Perplexity o Claude, que entregan respuestas inmediatas. Discursa incorpora la dimensión algorítmica en el diseño de cada discurso y ofrece un servicio específico de Answer Engine Optimization (AEO).')
add_body(doc, '• Auditoría de la huella digital ante los principales modelos de IA', indent=True)
add_body(doc, '• Optimización de contenidos para ser "citables" por LLMs', indent=True)
add_body(doc, '• Estrategia de contenido E-E-A-T (Experiencia, Expertise, Autoridad, Confiabilidad)', indent=True)
add_body(doc, '• Producción de piezas para el "internet de la respuesta"', indent=True)
add_body(doc, '• Monitoreo mensual de visibilidad en motores de respuesta', indent=True)

# Servicio 4
add_heading(doc, 'SERVICIO 4 — Identidades Digitales y Contenido Híbrido', 3)
add_body(doc, 'Un concepto. Cientos de formatos. La misma voz en todos los canales.', italic=True)
add_body(doc, 'Un discurso de alto nivel no termina en el podio. En Discursa transformamos cada discurso en un ecosistema de contenidos.')
add_body(doc, '• Adaptación multiplataforma: LinkedIn, posts, hilos, declaraciones para prensa, redes', indent=True)
add_body(doc, '• Traducción y localización estratégica con precisión cultural', indent=True)
add_body(doc, '• Portavoces digitales con HeyGen / Synthesia: avatares hiperrealistas 24/7', indent=True)
add_body(doc, '• Content MAGIA (Machine Augmented Generative Intelligence): un concepto → cientos de variaciones', indent=True)

# Servicio 5
add_heading(doc, 'SERVICIO 5 — Consultoría de Demanda, Crisis y Sentimiento', 3)
add_body(doc, 'Anticipa lo que tu audiencia quiere escuchar. Antes de que alguien más lo diga por ti.', italic=True)
add_body(doc, 'La IA permite ahora un análisis exhaustivo de la "demanda" real: lo que las audiencias sienten, necesitan y esperan. Este cambio de paradigma es la diferencia entre comunicar y resonar.')
add_body(doc, '• Análisis del clima narrativo previo al discurso', indent=True)
add_body(doc, '• Escucha social e inteligencia de audiencias (Brandwatch / Spiketrap)', indent=True)
add_body(doc, '• Monitoreo de reacción inmediata en medios digitales', indent=True)
add_body(doc, '• Reporte de impacto: qué se dijo, qué se replicó y qué interpretó la audiencia', indent=True)
add_body(doc, '• Protocolos de respuesta ante crisis: activamos respuestas rápidas basadas en datos', indent=True)

# Servicio 6
add_heading(doc, 'SERVICIO 6 — Coaching de Oratoria Asistido por IA', 3)
add_body(doc, 'Las métricas que la IA mide. La presencia que solo un experto humano puede desarrollar.', italic=True)
add_body(doc, 'El entrenamiento tradicional de portavoces se potencia al integrar la tecnología como un copiloto analítico.')
add_body(doc, '• Análisis de métricas del discurso con IA: muletillas, ritmo, tono, pausas (Yoodli / Orai)', indent=True)
add_body(doc, '• Sesiones de mentoría: inteligencia emocional, lenguaje corporal, sensibilidad cultural', indent=True)
add_body(doc, '• Simulación de entornos de audiencia en realidad virtual (VirtualSpeech)', indent=True)
add_body(doc, '• Preparación para entrevistas difíciles y comparecencias', indent=True)
add_body(doc, '• Desarrollo de portavoces institucionales para organizaciones', indent=True)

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
        ['Sesgos o lenguaje inadecuado', 'El discurso contiene afirmaciones políticamente incorrectas', 'Revisión experta de sensibilidad política y cultural'],
        ['Obsolescencia de información', 'El modelo no conoce eventos recientes', 'Integración de búsqueda en tiempo real + verificación actualizada'],
        ['Suplantación (deepfakes)', 'Creación de discursos falsos atribuidos al líder', 'Biometría de voz y marcas de agua digitales en contenidos oficiales'],
    ]
)

add_separator(doc)

# ══════════════════════════════════════════════════════════════════════════════
# 5. EL MÉTODO DISCURSA
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, '5. EL MÉTODO DISCURSA (Actualizado)', 2)
add_body(doc, 'Nuestro método integra IA en cada etapa del proceso creativo sin sustituir el criterio humano experto. La IA investiga, estructura y propone. El experto evalúa, decide y perfecciona.')
doc.add_paragraph()

pasos = [
    ('Paso 1 — Diagnóstico estratégico', 'Sesión directa con el cliente. Definición de objetivos, audiencias, contexto, riesgos y amenazas. Claude analiza el perfil público del cliente y el contexto del evento para anticipar oportunidades argumentativas y riesgos reputacionales.'),
    ('Paso 2 — Proyecto discursivo potenciado', 'Claude genera una primera propuesta de estructura argumentativa, mensajes clave y call to action con ingeniería de prompts especializada. Nuestros expertos validan, ajustan y personalizan.'),
    ('Paso 3 — Primer borrador con IA', 'Claude genera la primera versión integrando el Perfil de Voz del cliente (si existe), los mensajes clave definidos y los recursos retóricos adecuados para la audiencia. El escritor experto revisa y personaliza cada línea.'),
    ('Paso 4 — Revisión conjunta', 'Lectura con el cliente. Claude puede generar versiones alternativas de frases en tiempo real, acelerando el refinamiento.'),
    ('Paso 5 — Versión final, ensayo y distribución', 'Revisión, ensayo de pronunciación y estrategia de distribución: adaptaciones para plataformas digitales, propuesta de publicaciones y boletín de prensa.'),
]
for titulo, desc in pasos:
    p = doc.add_paragraph()
    r = p.add_run(titulo)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x1A, 0x6C, 0xFF)
    add_body(doc, desc, indent=True)
    doc.add_paragraph()

add_separator(doc)

# ══════════════════════════════════════════════════════════════════════════════
# 6. TARIFAS
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, '6. TARIFAS', 2)

add_table(doc,
    ['Servicio', 'Referencia de precio'],
    [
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
# 7. NOSOTROS
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, '7. NOSOTROS', 2)
add_body(doc, 'Discursa es la primera firma consultora en México especializada en la elaboración de discursos que integra de manera sistemática inteligencia artificial generativa en su proceso de trabajo.')
add_body(doc, 'Somos un grupo de escritores profesionales con más de 15 años de experiencia dedicada exclusivamente a la confección de piezas discursivas para tomadores de decisiones del sector público y privado. Conformamos la Red Discursa: una red de colaboración de escritores profesionales de discursos con miras al reconocimiento de este oficio y su eventual certificación.')

add_heading(doc, 'Perfil del Fundador', 3)
p = doc.add_paragraph()
r = p.add_run('Mtro. Raúl Hermosillo Carmona')
r.font.bold = True
r.font.size = Pt(12)
r.font.color.rgb = RGBColor(0x09, 0x2A, 0x4A)

add_body(doc, 'Licenciado en Sociología por la Universidad Autónoma Metropolitana. Maestro en Ciencias Políticas por la Universidad de Essex, Inglaterra.')
add_body(doc, 'Ha sido Director General Adjunto de Discursos de Presidencia de la República, Director General Adjunto de Seguimiento de Imagen Presidencial y Coordinador General de Mensaje Gubernamental en el Gobierno de Puebla.')
add_body(doc, 'Con más de 15 años de experiencia en la escritura de discursos de alto nivel, ha incorporado herramientas de inteligencia artificial generativa a su práctica profesional, posicionando a Discursa a la vanguardia de las tendencias globales en comunicación estratégica. Es uno de los primeros consultores en México en integrar Claude (Anthropic) de manera sistemática en el proceso de producción discursiva.')

add_separator(doc)

# ══════════════════════════════════════════════════════════════════════════════
# 8. RECOMENDACIONES ESTRATÉGICAS
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, '8. RECOMENDACIONES ESTRATÉGICAS DE SAMANTHA', 2)

add_heading(doc, 'Sobre el slogan', 3)
add_body(doc, '"El Arte del Discurso en la Era de la Inteligencia Artificial" es notablemente superior a "El poder de la palabra. Aumentado." como identidad de marca por tres razones:')
add_body(doc, '1. Especificidad: "Arte del Discurso" posiciona a Discursa en un territorio único.', indent=True)
add_body(doc, '2. Autoridad intelectual: "Arte" evoca oficio, tradición y maestría. Coherente con los 15 años de historia real.', indent=True)
add_body(doc, '3. Contraste dramático: La tensión entre "Arte" (lo humano) y "Era de la IA" (lo tecnológico) es exactamente la propuesta de valor de Discursa hecha título.', indent=True)
add_body(doc, 'Recomendación: Adoptar "El Arte del Discurso en la Era de la Inteligencia Artificial" como subtítulo o línea de posicionamiento. Conservar "El poder de la palabra. Aumentado." como tagline operativo.', bold=True)

add_heading(doc, 'Sobre el sitio web', 3)
add_body(doc, 'Tres elementos del v2.1 que deben aparecer en el sitio y actualmente no están:')
add_body(doc, '1. El perfil del fundador con sus credenciales reales — "15 años escribiendo para presidentes de la República" es el diferenciador más poderoso de Discursa.', indent=True)
add_body(doc, '2. El Protocolo de Confidencialidad como sección o módulo visible — argumento de venta crítico para clientes de gobierno.', indent=True)
add_body(doc, '3. La tabla comparativa "Enfoque tradicional vs. Discursa con IA" — convierte el argumento en visual claro y fácil de compartir.', indent=True)

add_heading(doc, 'Frase maestra para reuniones de ventas', 3)
p = doc.add_paragraph()
p.paragraph_format.left_indent = Inches(0.3)
r = p.add_run('"En Discursa no elegimos entre experiencia humana e inteligencia artificial. Las combinamos. Porque el discurso que necesitas merece lo mejor de ambos mundos."')
r.font.italic = True
r.font.size = Pt(12)
r.font.color.rgb = RGBColor(0x09, 0x2A, 0x4A)

add_separator(doc)

# ══════════════════════════════════════════════════════════════════════════════
# 9. PALABRAS CLAVE SEO / AEO
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, '9. PALABRAS CLAVE SEO / AEO', 2)
add_body(doc, 'Conservar: discursólogo · escritor de discursos profesional · estrategias argumentativas · mensaje gubernamental · comunicación política · storytelling · discursos de campaña · discurso corporativo')
add_body(doc, 'Agregar:', bold=True)
keywords = [
    'Discursos con inteligencia artificial',
    'Speechwriting con IA · Claude Anthropic discursos',
    'Primera firma de discursos con IA en México',
    'Curaduría estratégica de discursos',
    'Perfil de Voz con IA · fine-tuning discursos',
    'Visibilidad algorítmica de líderes · AEO para líderes',
    'Protocolo de confidencialidad IA para directivos',
    'Arte del discurso · inteligencia dual',
]
for kw in keywords:
    add_body(doc, f'• {kw}', indent=True)

doc.add_paragraph()
add_separator(doc)
p = doc.add_paragraph()
r = p.add_run('Fin del documento v2.1  |  Preparado por Samantha — Equipo Klebher para Discursa')
r.font.size = Pt(9)
r.font.italic = True
r.font.color.rgb = RGBColor(0x88, 0x88, 0x88)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER

# ── Guardar ────────────────────────────────────────────────────────────────────
output = '/Users/raulhermosillocarmona/Klebher/Proyectos/Discursa/01_Estrategia/DISCURSA_Propuesta_Servicios_v2.1.docx'
doc.save(output)
print(f'Guardado: {output}')
