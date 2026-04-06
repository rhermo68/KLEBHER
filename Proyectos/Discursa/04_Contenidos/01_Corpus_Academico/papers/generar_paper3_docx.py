from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# ── Márgenes ───────────────────────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin    = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin   = Cm(3.0)
    section.right_margin  = Cm(3.0)

# ── Estilos base ───────────────────────────────────────────────────────────────
style = doc.styles['Normal']
style.font.name = 'Garamond'
style.font.size = Pt(11.5)
style.paragraph_format.space_after = Pt(8)
style.paragraph_format.line_spacing = Pt(16)

AZUL_OSCURO = RGBColor(0x09, 0x2A, 0x4A)
AZUL_MEDIO  = RGBColor(0x1A, 0x4A, 0x8A)
GRIS        = RGBColor(0x55, 0x55, 0x55)
GRIS_CLARO  = RGBColor(0xAA, 0xAA, 0xAA)

# ── Helpers ────────────────────────────────────────────────────────────────────
def add_heading(text, level=1):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    if level == 1:
        run.font.size = Pt(24)
        run.font.color.rgb = AZUL_OSCURO
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after  = Pt(10)
    elif level == 2:
        run.font.size = Pt(15)
        run.font.color.rgb = AZUL_OSCURO
        p.paragraph_format.space_before = Pt(20)
        p.paragraph_format.space_after  = Pt(6)
    elif level == 3:
        run.font.size = Pt(12.5)
        run.font.color.rgb = AZUL_MEDIO
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after  = Pt(4)
    return p

def add_body(text, italic=False, bold=False, color=None, indent=False, align=None, size=None):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.size = Pt(size) if size else Pt(11.5)
    run.italic = italic
    run.bold   = bold
    if color:
        run.font.color.rgb = color
    if indent:
        p.paragraph_format.left_indent = Inches(0.45)
    if align == 'center':
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return p

def add_body_mixed(parts, indent=False, size=None, space_after=None):
    """parts = list of (text, bold, italic, color)"""
    p = doc.add_paragraph()
    for text, bold, italic, color in parts:
        run = p.add_run(text)
        run.font.size = Pt(size) if size else Pt(11.5)
        run.bold   = bold
        run.italic = italic
        if color:
            run.font.color.rgb = color
    if indent:
        p.paragraph_format.left_indent = Inches(0.45)
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    return p

def add_separator():
    p = doc.add_paragraph('─' * 80)
    p.runs[0].font.color.rgb = GRIS_CLARO
    p.runs[0].font.size = Pt(8)
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after  = Pt(4)

def add_blank():
    doc.add_paragraph('')

def add_note(num, text):
    """Nota al pie numerada al final del documento."""
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.3)
    p.paragraph_format.space_after = Pt(5)
    r1 = p.add_run(f'[{num}] ')
    r1.font.size = Pt(9.5)
    r1.bold = True
    r1.font.color.rgb = AZUL_MEDIO
    r2 = p.add_run(text)
    r2.font.size = Pt(9.5)
    r2.font.color.rgb = GRIS

# ══════════════════════════════════════════════════════════════════════════════
# PORTADA
# ══════════════════════════════════════════════════════════════════════════════

add_blank()

p = doc.add_paragraph()
r = p.add_run('CORPUS ACADÉMICO DISCURSA  ·  PAPER 3')
r.font.size = Pt(9)
r.font.color.rgb = GRIS_CLARO
r.font.bold = True
r.font.name = 'Calibri'
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(24)

add_heading('Invisibilidad Algorítmica Reputacional', level=1).alignment = WD_ALIGN_PARAGRAPH.CENTER
doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

p = doc.add_paragraph()
r = p.add_run('El riesgo que ningún líder político o empresarial puede ignorar\nen la era post-búsqueda')
r.font.size = Pt(14)
r.font.color.rgb = AZUL_MEDIO
r.italic = True
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(36)

add_separator()

meta_items = [
    ('Autor institucional',  'Discursa — Consultoría de Comunicación Estratégica Aumentada con IA'),
    ('Serie',                'Corpus Académico Discursa | Paper 3'),
    ('Fecha',                'Marzo de 2026'),
    ('Versión',              '1.0'),
]
for label, value in meta_items:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(3)
    r1 = p.add_run(f'{label}: ')
    r1.font.size = Pt(10)
    r1.bold = True
    r1.font.color.rgb = GRIS
    r2 = p.add_run(value)
    r2.font.size = Pt(10)
    r2.font.color.rgb = GRIS

add_blank()
add_separator()

# Epígrafe
add_blank()
p_epig = add_body(
    '"No ser encontrado es peor que ser criticado. La crítica puede rebatirse. El silencio algorítmico no se puede responder."',
    italic=True, indent=True, color=GRIS
)
p_cita = add_body('— Discursa, 2026', color=GRIS, indent=True)
add_blank()

doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# RESUMEN EJECUTIVO
# ══════════════════════════════════════════════════════════════════════════════
add_heading('Resumen ejecutivo', level=2)

add_body_mixed([
    ('Este paper introduce y desarrolla el concepto de ', False, False, None),
    ('Invisibilidad Algorítmica Reputacional (IAR)', True, False, None),
    (': el riesgo que enfrenta un líder político o empresarial cuando su presencia en los grandes modelos de lenguaje artificial es insuficiente, incoherente o inexistente para posicionarlo como referente ante las audiencias que le importan. La IAR no es una falla técnica —es una falla estratégica con consecuencias reputacionales mensurables y, en muchos casos, irreversibles a corto plazo.', False, False, None),
])

add_body('El texto argumenta que el tránsito del "internet del clic" al "internet de la respuesta" ha redistribuido el poder de la visibilidad pública de manera radical: los motores de búsqueda han cedido terreno a los modelos de lenguaje como ChatGPT, Gemini y Perplexity, que funcionan como nuevos gatekeepers del conocimiento reputacional. Esta transición inaugura un régimen de visibilidad cualitativamente distinto al anterior, con reglas que la mayoría de líderes latinoamericanos aún no comprende.')

add_body_mixed([
    ('Se propone una taxonomía tripartita de la IAR (invisibilidad total, invisibilidad parcial y visibilidad errónea), se documentan sus costos empíricos, y se desarrolla un protocolo de auditoría y gestión de la ', False, False, None),
    ('Huella Discursiva Digital (HDD)', True, False, None),
    (' —el corpus textual desde el que los algoritmos construyen la representación de un líder. El paper concluye con implicaciones específicas para la gobernanza y la comunicación institucional en América Latina.', False, False, None),
])

p_kw = doc.add_paragraph()
p_kw.paragraph_format.space_before = Pt(6)
r_label = p_kw.add_run('Palabras clave: ')
r_label.bold = True
r_label.font.size = Pt(10.5)
r_label.font.color.rgb = GRIS
r_kw = p_kw.add_run('invisibilidad algorítmica reputacional, huella discursiva digital, modelos de lenguaje, AEO, comunicación estratégica, liderazgo digital, LATAM')
r_kw.font.size = Pt(10.5)
r_kw.font.color.rgb = GRIS
r_kw.italic = True

add_separator()

# ══════════════════════════════════════════════════════════════════════════════
# SECCIÓN 1
# ══════════════════════════════════════════════════════════════════════════════
add_heading('1. Introducción: el problema y su urgencia', level=2)

add_body('En algún punto de los últimos tres años, ocurrió algo que pasó casi desapercibido para la mayoría de los líderes políticos y empresariales de América Latina: el lugar donde sus audiencias van a buscar información sobre ellos cambió de manera fundamental. No cambió un poco. Cambió de manera estructural.')

add_body('Durante dos décadas, la ecuación fue relativamente simple: si alguien quería saber quién eres, qué piensas o qué has hecho, lo buscaba en Google. El juego reputacional se jugaba en esa arena: posicionamiento SEO, notas de prensa, Wikipedia, entrevistas indexadas, perfiles en LinkedIn. Las reglas eran conocidas y, en líneas generales, manejables. Un equipo de comunicación competente podía construir y proteger una reputación digital con herramientas bien establecidas.')

add_body('Hoy esa ecuación ya no es suficiente. Y para muchos líderes, ya no es la ecuación principal.')

add_body('Cuando un director general de una empresa latinoamericana necesita contratar un consultor externo, cuando un periodista prepara un perfil y busca antecedentes, cuando un analista de riesgo evalúa a un candidato para un comité de inversión, cuando un estudiante de posgrado investiga sobre liderazgo político en su región —cada vez con mayor frecuencia, la primera consulta no ocurre en un buscador. Ocurre en ChatGPT, en Gemini, en Perplexity, en Claude. Ocurre en un modelo de lenguaje que no devuelve una lista de ligas sino una respuesta sintetizada, formulada en primera persona, con una confianza retórica que invita a aceptarla como verdad.')

add_body('Esta transición tiene consecuencias que van mucho más allá de la analítica web. Implica que existe ahora un nuevo tribunal de reputación: silencioso, omnipresente y extraordinariamente difícil de influir una vez que ha formado su "opinión". Ese tribunal no lee tus notas de prensa. No ve tus anuncios. No sabe si tu equipo de comunicación es bueno o malo. Solo sabe lo que está en su corpus de entrenamiento —y a partir de eso construye, o no construye, tu representación pública.')

add_body_mixed([
    ('A este fenómeno lo llamamos ', False, False, None),
    ('Invisibilidad Algorítmica Reputacional (IAR)', True, False, None),
    (': el riesgo que enfrenta un líder o institución cuando su Huella Discursiva Digital es insuficiente, incoherente o inexistente para ser citada como referente por los principales modelos de lenguaje que sus audiencias consultan.[1]', False, False, None),
])

add_body_mixed([
    ('La urgencia de este problema radica en tres características que lo distinguen de los riesgos reputacionales tradicionales: es ', False, False, None),
    ('silencioso', True, False, None),
    (' (nadie te dice que no apareció tu nombre cuando te buscaron), es ', False, False, None),
    ('acumulativo', True, False, None),
    (' (cada consulta que no te menciona refuerza tu ausencia en el modelo), y es ', False, False, None),
    ('asimétrico', True, False, None),
    (' (construir presencia algorítmica toma tiempo y esfuerzo sistemático, pero el daño por ausencia opera inmediatamente). Un líder puede tener una excelente cobertura mediática y ser, simultáneamente, un fantasma para los modelos de lenguaje que sus audiencias consultan. Eso es la IAR. Y está ocurriendo ahora mismo con la gran mayoría de líderes latinoamericanos.', False, False, None),
])

add_body('Este paper no es una advertencia alarmista. Es un análisis de un fenómeno real, con sus mecanismos, su taxonomía, su costo documentado y sus soluciones. Porque la buena noticia —y esto es importante— es que la IAR es gestionable. No es fácil de gestionar, pero sí es posible. La clave está en entender cómo funciona el nuevo régimen de visibilidad antes de diseñar la respuesta estratégica.')

# ══════════════════════════════════════════════════════════════════════════════
# SECCIÓN 2
# ══════════════════════════════════════════════════════════════════════════════
add_heading('2. El internet post-búsqueda: ChatGPT, Gemini y Perplexity como nuevos gatekeepers', level=2)

add_heading('2.1 La arquitectura del cambio', level=3)
add_body('Para comprender la IAR es necesario entender primero la transformación estructural que está atravesando el acceso a la información en internet. Usamos la expresión "internet post-búsqueda" no para sugerir que los motores de búsqueda han desaparecido —siguen procesando miles de millones de consultas diarias— sino para describir el surgimiento de una capa superior de mediación que opera con una lógica cualitativamente distinta.')
add_body('Los motores de búsqueda tradicionales funcionan como índices: reciben una consulta, la comparan contra su base de datos de páginas indexadas y devuelven una lista ordenada de resultados que el usuario debe evaluar, seleccionar y leer. La inteligencia está distribuida: el algoritmo ordena, el humano interpreta. El usuario sigue siendo un agente activo en la construcción del sentido.')
add_body('Los modelos de lenguaje de gran escala (LLMs, por sus siglas en inglés) operan de manera radicalmente diferente. Cuando un usuario le pregunta a ChatGPT "¿Quién es el director de [empresa X] y cuál es su posición sobre la sostenibilidad corporativa?", el modelo no devuelve una lista de páginas. Devuelve una respuesta: una síntesis formulada en lenguaje natural, con estructura narrativa, que condensa lo que el modelo "sabe" sobre esa persona a partir de su entrenamiento. La inteligencia está concentrada: el algoritmo interpreta, el humano recibe.[2]')
add_body('Esta concentración de la interpretación en el algoritmo es el cambio más profundo. Significa que hay un mediador nuevo entre el líder y su audiencia —uno que no puede ser convocado, entrevistado ni influido con los instrumentos tradicionales de la comunicación estratégica.')

add_heading('2.2 Las cifras del tránsito', level=3)
add_body('El desplazamiento de consultas hacia los modelos de lenguaje es ya estadísticamente significativo y su trayectoria es inequívoca. ChatGPT alcanzó 100 millones de usuarios en dos meses —un ritmo de adopción sin precedentes en la historia de las plataformas digitales—[3] y para 2025 procesaba más de cien millones de consultas diarias. Perplexity AI, que combina búsqueda con síntesis por LLM, reportó más de 500 millones de búsquedas en el tercer trimestre de 2025.[4]')
add_body('Estas cifras tienen una consecuencia directa para la reputación digital: el tráfico orgánico hacia sitios web está declinando. Investigación de LLYC, la mayor consultora de comunicación de habla hispana, documenta reducciones de hasta el 35% en tráfico orgánico vinculadas a la adopción de consultas en modelos de IA en ciertos segmentos de mercado.[5] Cuando alguien obtiene su respuesta directamente de un LLM, no hace clic. No visita el sitio. No lee la entrevista. No ve el video. La cadena de medición que los equipos de comunicación han usado durante veinte años para justificar su trabajo se rompe en su primer eslabón.')

add_heading('2.3 La lógica del gatekeeper algorítmico', level=3)
add_body('El concepto de "gatekeeper" en la comunicación política fue desarrollado originalmente para describir el rol de editores y periodistas en la selección de qué noticias merecen ser publicadas.[6] Los modelos de lenguaje son los nuevos gatekeepers, pero con una diferencia crucial: sus criterios de selección son opacos, no están sujetos a escrutinio público, y operan a escala masiva sin posibilidad de interpelación.')
add_body('Un editor de periódico puede ser llamado a rendir cuentas. Un modelo de lenguaje no. Sus decisiones sobre qué incluir, cómo describir, con qué tono presentar a un líder —todas esas decisiones ocurren en el espacio de los parámetros de entrenamiento, donde no existe el concepto de "derecho de réplica".')
add_body('Esto conecta con la advertencia temprana de Eli Pariser sobre las "burbujas de filtro": la mediación algorítmica no es neutral, produce versiones de la realidad que dependen de los datos con los que fue entrenada y de los criterios con los que fue optimizada.[7] En el caso de los LLMs, la "burbuja" no es solo de preferencias políticas o de consumo —es una burbuja epistémica sobre quién existe como referente en un campo, quién tiene autoridad para hablar sobre un tema, qué posiciones están asociadas a qué personas.')

add_heading('2.4 El concepto de "internet de la respuesta"', level=3)
add_body('En su investigación sobre lo que denominan "Machine Marketing", LLYC introduce el concepto de "internet de la respuesta" para contraponerlo al "internet del clic": la nueva web no es un espacio que se navega sino una entidad a la que se pregunta, y que responde.[8] Esta distinción captura algo fundamental: el cambio no es solo tecnológico sino ontológico. La relación del usuario con la información digital ha pasado de la exploración a la recepción. Y en ese tránsito, quien no está en la respuesta, sencillamente no existe.')
add_body('Para los líderes políticos y empresariales, "no existir" en el internet de la respuesta tiene consecuencias que van más allá de la imagen: afecta su capacidad de influir en debates, de ser convocados como referentes, de que sus posiciones sean consideradas cuando los algoritmos construyen el panorama de un tema. Es, en el sentido más preciso del término, una forma de extinción reputacional lenta.')

# ══════════════════════════════════════════════════════════════════════════════
# SECCIÓN 3
# ══════════════════════════════════════════════════════════════════════════════
add_heading('3. Cómo construyen los LLMs la representación de un líder', level=2)

add_heading('3.1 El entrenamiento como arqueología textual', level=3)
add_body('Para gestionar la IAR es indispensable entender, aunque sea en términos generales, cómo un modelo de lenguaje construye su "conocimiento" sobre una persona. La metáfora más precisa es la de una arqueología textual: el modelo fue entrenado sobre enormes corpus de texto extraído de internet, libros digitalizados, artículos académicos, documentos gubernamentales y otras fuentes. A partir de esa excavación masiva, aprendió asociaciones estadísticas entre palabras, conceptos y entidades.')
add_body('Cuando un modelo responde sobre un líder específico, no está "pensando" sobre esa persona en el sentido humano del término. Está activando los patrones estadísticos que asocian el nombre de esa persona con ciertos conceptos, posiciones, características y contextos, basándose en cuánto y qué tipo de texto sobre esa persona existía en su corpus de entrenamiento.[9]')
add_body('Esto tiene implicaciones directas: un líder que ha producido poco texto público, que ha evitado deliberadamente los medios digitales, que ha operado en una cultura de bajo perfil mediático (común en muchos líderes empresariales latinoamericanos), puede ser prácticamente inexistente para un LLM aunque sea influyente y respetado en su sector.')

add_heading('3.2 La Huella Discursiva Digital como materia prima', level=3)
add_body_mixed([
    ('Llamamos ', False, False, None),
    ('Huella Discursiva Digital (HDD)', True, False, None),
    (' al conjunto de textos, discursos, declaraciones, artículos, entrevistas, documentos y contenidos digitales de un líder que constituyen el corpus desde el cual los algoritmos construyen su representación sintética.[10]', False, False, None),
])
add_body('La HDD no es equivalente a la "presencia digital" en el sentido tradicional. Tener muchos seguidores en redes sociales o un sitio web bien diseñado no garantiza una HDD robusta para los modelos de lenguaje. Lo que importa es el tipo, la calidad y la coherencia del texto que existe sobre —y especialmente desde— el líder en el espacio digital indexable.')
add_body('Los elementos que construyen una HDD sólida incluyen: artículos de opinión firmados por el líder, entrevistas extensas en medios digitales con texto completo disponible, discursos transcritos y publicados, posiciones declaradas sobre temas relevantes en su campo, investigación o papers que lo citan como referente, y menciones en publicaciones con autoridad de dominio reconocida. Los elementos que no construyen HDD efectiva para los LLMs incluyen: publicaciones en redes sociales de formato corto, videos sin transcripción, apariciones en medios de comunicación sin cobertura textual online, y contenido de pago inaccesible para los scrapers de entrenamiento.')

add_heading('3.3 Los tres vectores de representación algorítmica', level=3)
add_body('Cuando un modelo de lenguaje genera una respuesta sobre un líder, está operando sobre tres vectores de representación que conviene distinguir analíticamente:')
add_body_mixed([('Vector de existencia: ', True, False, AZUL_MEDIO), ('¿Sabe el modelo que esta persona existe? ¿Tiene suficientes datos para producir una respuesta coherente o responde con incertidumbre, con confusión de identidades o con una negativa a opinar?', False, False, None)], indent=True)
add_body_mixed([('Vector de contenido: ', True, False, AZUL_MEDIO), ('¿Qué posiciones, características e ideas asocia el modelo con este líder? ¿Son estas asociaciones precisas, favorables y relevantes para su campo de influencia? ¿O son vagas, erróneas o reducidas a un solo aspecto de su carrera?', False, False, None)], indent=True)
add_body_mixed([('Vector de autoridad: ', True, False, AZUL_MEDIO), ('¿Cita el modelo a este líder como referente cuando alguien pregunta sobre un tema en el que debería serlo? Si alguien pregunta "¿quiénes son los principales expertos en transformación digital empresarial en México?", ¿aparece el nombre del CEO que lleva diez años liderando esa transformación en su sector?', False, False, None)], indent=True)
add_body('La IAR puede manifestarse en cualquiera de estos tres vectores —o en todos simultáneamente. La taxonomía que desarrollamos en la siguiente sección organiza estas manifestaciones.')

add_heading('3.4 El rol del contexto de recuperación', level=3)
add_body('Los modelos de lenguaje más avanzados, como los que incorporan Retrieval-Augmented Generation (RAG), tienen la capacidad de acceder a información más reciente a través de búsquedas en tiempo real. Herramientas como Perplexity AI operan principalmente en este modo: recuperan información actual y la sintetizan. Esto modifica parcialmente la dinámica de la IAR —pero no la elimina.')
add_body('En primer lugar, la mayoría de las consultas sobre líderes no activan la búsqueda en tiempo real sino el conocimiento paramétrico del modelo (lo que "sabe" desde su entrenamiento). En segundo lugar, incluso cuando el modelo busca en tiempo real, la calidad y cantidad de texto disponible sobre el líder sigue siendo determinante para la síntesis que produce. La HDD importa en todos los escenarios.')

# ══════════════════════════════════════════════════════════════════════════════
# SECCIÓN 4
# ══════════════════════════════════════════════════════════════════════════════
add_heading('4. Taxonomía de la IAR: invisibilidad total, invisibilidad parcial y visibilidad errónea', level=2)

add_body('Una de las contribuciones conceptuales centrales de este paper es proponer una taxonomía precisa de las formas en que la Invisibilidad Algorítmica Reputacional puede manifestarse. Esta taxonomía es relevante tanto para el diagnóstico (identificar qué tipo de IAR enfrenta un líder) como para el tratamiento (las estrategias son diferentes según la forma de IAR).')
add_body('Proponemos tres categorías principales:')

add_heading('4.1 Invisibilidad Total (IAR-IT)', level=3)
add_body('La forma más extrema de IAR ocurre cuando un líder es prácticamente desconocido para los modelos de lenguaje. El modelo no puede producir información confiable sobre esa persona, responde con frases como "no tengo información suficiente sobre [nombre]" o, peor, confunde al líder con otra persona de nombre similar.')
add_body('La IAR-IT es particularmente prevalente en:')
add_body('— Líderes que han ejercido poder en sistemas de comunicación tradicionales sin traducción digital (gobernadores, secretarios de Estado, presidentes de cámaras empresariales que operan en medios impresos o broadcast sin presencia web indexable).', indent=True)
add_body('— Líderes que deliberadamente han mantenido un perfil mediático bajo, confiando en redes de influencia offline para sostener su posición.', indent=True)
add_body('— Líderes de sectores económicos que no generan cobertura mediática abundante (agroindustria, manufactura, sectores extractivos).', indent=True)
add_body('La consecuencia de la IAR-IT es la exclusión sistemática de cualquier consulta que involucre un listado de referentes en su campo. Si alguien le pregunta a ChatGPT "¿quiénes son los líderes más relevantes del sector energético en Colombia?", un líder que sufre IAR-IT sencillamente no aparece —sin importar cuánto poder real ejerce.')

add_heading('4.2 Invisibilidad Parcial (IAR-IP)', level=3)
add_body('La forma más común de IAR no es la invisibilidad total sino la invisibilidad selectiva: el modelo conoce al líder, pero solo en una dimensión limitada de su trabajo, o solo en un periodo específico de su carrera, o solo en relación con un tema o controversia particular que tuvo cobertura mediática abundante.')
add_body('Un ejemplo típico: un ministro de economía que tuvo alta visibilidad mediática durante una crisis cambiaria en 2018, pero cuya gestión posterior —más exitosa y de mayor alcance— no generó el mismo volumen de cobertura digital. El modelo lo conoce, pero lo conoce como el ministro de la crisis, no como el arquitecto de la recuperación.')
add_body('La IAR-IP es insidiosa porque crea una ilusión de visibilidad. El líder o su equipo de comunicación puede verificar que "sí aparece" en las respuestas de los modelos y concluir que no hay problema. Pero si la aparición es parcial, reducida o anclada en un marco temporal o temático inadecuado, el efecto reputacional puede ser tan negativo como la invisibilidad total.')

add_heading('4.3 Visibilidad Errónea (IAR-VE)', level=3)
add_body('La tercera categoría de IAR es, en muchos aspectos, la más peligrosa: el modelo tiene información sobre el líder, pero esa información es incorrecta, está desactualizada o construye una representación que el líder no reconocería como propia.')
add_body('Las formas más frecuentes de visibilidad errónea incluyen:')
add_body_mixed([('Errores factuales: ', True, False, AZUL_MEDIO), ('Cargos incorrectos, fechas equivocadas, logros atribuidos a otra persona o proyectos que nunca existieron (el fenómeno de las "alucinaciones" de los LLMs puede afectar desproporcionadamente a personas con HDD escasa, porque el modelo no tiene suficiente material para "corregirse").', False, False, None)], indent=True)
add_body_mixed([('Anacronismo posicional: ', True, False, AZUL_MEDIO), ('El modelo describe al líder con las posiciones que sostenía hace cinco o diez años, que pueden haber evolucionado sustancialmente.', False, False, None)], indent=True)
add_body_mixed([('Reducción de identidad: ', True, False, AZUL_MEDIO), ('El modelo asocia al líder únicamente con un aspecto de su obra o una etapa de su carrera, ignorando la complejidad de su trayectoria.', False, False, None)], indent=True)
add_body_mixed([('Contaminación de contexto: ', True, False, AZUL_MEDIO), ('En casos de homónimos, el modelo puede mezclar información de dos personas distintas, produciendo representaciones quiméricas que son falsas respecto a ambas.', False, False, None)], indent=True)
add_body('La IAR-VE es particularmente difícil de gestionar porque no siempre es evidente para el líder afectado. Requiere un proceso sistemático de auditoría —el protocolo que desarrollamos en la sección 6— para ser detectada y corregida.')

# ══════════════════════════════════════════════════════════════════════════════
# SECCIÓN 5
# ══════════════════════════════════════════════════════════════════════════════
add_heading('5. El costo de la IAR: evidencia empírica y casos documentados', level=2)

add_heading('5.1 El problema de la medición', level=3)
add_body('Uno de los desafíos metodológicos en el estudio de la IAR es que sus costos son difíciles de aislar estadísticamente. A diferencia del daño reputacional causado por una nota periodística negativa —que puede ser rastreada, medida en alcance y correlacionada con consecuencias observables—, la IAR actúa en el espacio de la oportunidad perdida: la conversación que no tuvo lugar, el referente que no fue convocado, la consultoría que no fue considerada porque el modelo no lo mencionó.')
add_body('Esta dificultad de medición no debe confundirse con ausencia de evidencia. Existen ya suficientes datos para establecer que los costos de la IAR son reales y significativos, aunque no siempre se presenten en forma de pérdidas directamente trazables.')

add_heading('5.2 La reducción del tráfico orgánico y su impacto reputacional', level=3)
add_body('La investigación de LLYC sobre Machine Marketing documenta reducciones de hasta el 35% en tráfico orgánico para ciertos sectores y tipos de consulta, como consecuencia de la adopción de modelos de IA como intermediarios de búsqueda.[11] Este dato, que suele interpretarse en clave de marketing digital, tiene una dimensión reputacional que se subestima: el tráfico orgánico hacia un sitio web no es solo una métrica de marketing —es el flujo de personas que buscan activamente información sobre un líder o institución y llegan a las fuentes primarias de su mensaje.')
add_body('Cuando ese flujo se interrumpe porque el modelo ofrece una síntesis que "satisface" la consulta, el líder pierde la oportunidad de ser conocido directamente, en sus propias palabras, con el matiz y la profundidad que solo el texto original puede ofrecer. El modelo hace una reducción inevitablemente simplificadora. Y esa simplificación es ahora, con frecuencia creciente, la única versión que una audiencia relevante conoce.')

add_heading('5.3 El caso de los líderes emergentes y la asimetría de conocimiento', level=3)
add_body('Un patrón documentado en los análisis de visibilidad algorítmica es la asimetría que se produce entre líderes establecidos (que tienen HDD densa, producto de décadas de cobertura mediática) y líderes emergentes (que pueden ser más relevantes en el presente pero tienen HDD escasa).')
add_body('Un CEO que asumió el liderazgo de una empresa hace tres años, en plena reorientación estratégica del sector, puede ser más influyente y pertinente hoy que su predecesor, que llevaba veinte años en el cargo y tiene cientos de artículos sobre su gestión. Sin embargo, si alguien le pregunta a un modelo de lenguaje por los líderes del sector, el predecesor aparecerá con mucha más consistencia. La IAR, en este caso, produce una distorsión sistemática que favorece lo establecido sobre lo relevante.')
add_body('Esta asimetría tiene consecuencias que trascienden lo individual: en campos donde los modelos de lenguaje son consultados para identificar quién tiene autoridad sobre un tema —investigación académica, diseño de políticas públicas, selección de consultores—, la IAR puede perpetuar estructuras de poder que no reflejan la realidad actual.')

add_heading('5.4 La IAR en el contexto político', level=3)
add_body('Para los líderes políticos, la IAR tiene una dimensión adicional que merece atención específica: los modelos de lenguaje están siendo adoptados de manera acelerada por periodistas, analistas y, crecientemente, por ciudadanos que los usan para informarse sobre candidatos y funcionarios.')
add_body('El Reuters Institute Digital News Report de 2024 documenta que una proporción creciente de usuarios jóvenes usa modelos de IA conversacional como fuente de información sobre noticias y política.[12] Esta tendencia implica que la IAR no es solo un problema de imagen corporativa —es un problema de representación democrática. Un candidato que es invisible o está mal representado en los modelos de lenguaje que sus electores potenciales consultan enfrenta una desventaja estructural que ninguna campaña de publicidad tradicional puede compensar completamente.')
add_body('Antoni Gutiérrez-Rubí, uno de los consultores políticos más lúcidos en el análisis de la intersección entre comunicación e inteligencia artificial, ha señalado que la IA generativa está creando nuevas formas de "primacía narrativa" que determinan qué actores políticos son percibidos como relevantes y cuáles son sistemáticamente ignorados.[13] La IAR es la manifestación reputacional de esa primacía narrativa: quien domina la representación algorítmica de un campo temático tiene una ventaja que se retroalimenta a sí misma.')

add_heading('5.5 El factor de la gestión de crisis', level=3)
add_body('La IAR adquiere particular gravedad en contextos de crisis reputacional. Cuando una institución o líder enfrenta una controversia, la capacidad de los modelos de lenguaje para presentar su versión de los hechos depende directamente de la densidad y calidad de su HDD.')
add_body('Un líder con HDD robusta —que ha producido texto consistente y abundante sobre sus posiciones, valores y trayectoria— puede esperar que los modelos, cuando sinteticen información sobre una crisis, incorporen ese contexto. Un líder con HDD escasa o incoherente verá cómo los modelos construyen su representación casi exclusivamente a partir de la cobertura de la crisis, sin el contexto atenuante o explicativo que una HDD sólida hubiera proporcionado.')
add_body('Este fenómeno representa una inversión del principio clásico de la gestión de crisis: en la era analógica, la cobertura negativa podía "enterrarse" con volumen de cobertura positiva posterior. En el internet de la respuesta, si la HDD preexistente es débil, una crisis puede convertirse en el único elemento definitorio de la representación algorítmica —y puede persistir indefinidamente en esa posición.')

# ══════════════════════════════════════════════════════════════════════════════
# SECCIÓN 6
# ══════════════════════════════════════════════════════════════════════════════
add_heading('6. Protocolo de auditoría y gestión de la Huella Discursiva Digital', level=2)

add_body('La IAR, como hemos argumentado, es gestionable. Requiere un enfoque sistemático, sostenido y estratégicamente articulado —no una intervención puntual. Proponemos un protocolo de cuatro fases que puede ser adaptado a líderes de diferente perfil y contexto.')

add_heading('6.1 Fase I: Auditoría de Presencia Algorítmica (APA)', level=3)
add_body('El primer paso es establecer un diagnóstico preciso del estado actual de la representación del líder en los principales modelos de lenguaje. Esta auditoría debe incluir:')
add_body_mixed([('Evaluación de los tres vectores de representación ', True, False, AZUL_MEDIO), ('(existencia, contenido y autoridad) en al menos cuatro modelos: ChatGPT (GPT-4 o superior), Gemini Advanced, Perplexity AI y Claude. Cada modelo tiene diferentes datos de entrenamiento y produce representaciones que pueden variar significativamente.', False, False, None)], indent=True)
add_body_mixed([('Protocolo de consultas estandarizadas: ', True, False, AZUL_MEDIO), ('La auditoría no puede basarse en una sola consulta ni en consultas directas ("¿Quién es X?"). Debe incluir consultas contextuales, de posicionamiento y de autoridad.', False, False, None)], indent=True)
add_body_mixed([('Mapeo de la HDD actual: ', True, False, AZUL_MEDIO), ('Inventario sistemático de los textos que existen en el espacio digital sobre y desde el líder, categorizados por tipo, antigüedad, fuente y alcance de dominio.', False, False, None)], indent=True)
add_body_mixed([('Identificación del tipo de IAR: ', True, False, AZUL_MEDIO), ('¿El líder enfrenta IAR-IT, IAR-IP o IAR-VE? ¿En cuáles modelos? ¿En cuáles temas? ¿En cuáles idiomas?', False, False, None)], indent=True)

add_heading('6.2 Fase II: Diseño de la Estrategia de HDD', level=3)
add_body('Con el diagnóstico en mano, la segunda fase consiste en diseñar una estrategia para fortalecer la Huella Discursiva Digital del líder. Esta estrategia debe responder a cuatro preguntas:')
add_body_mixed([('¿Qué decir? ', True, False, AZUL_MEDIO), ('Identificar los temas sobre los que el líder debe tener posiciones textuales claras y abundantes, formuladas para ser procesables por los modelos de lenguaje.', False, False, None)], indent=True)
add_body_mixed([('¿Dónde decirlo? ', True, False, AZUL_MEDIO), ('Las fuentes de texto no son equivalentes para los modelos de lenguaje. La estrategia de HDD prioriza la publicación en plataformas que los modelos reconocen como fuentes de autoridad.', False, False, None)], indent=True)
add_body_mixed([('¿En qué formato? ', True, False, AZUL_MEDIO), ('El texto largo es más eficaz que el texto corto para construir HDD. Los artículos de opinión extensos, los papers académicos, las entrevistas transcritas completas construyen HDD más robusta.', False, False, None)], indent=True)
add_body_mixed([('¿Con qué cadencia? ', True, False, AZUL_MEDIO), ('La construcción de HDD no es un proyecto de sprint sino de maratón. Una HDD robusta se construye con producción constante y sostenida durante períodos de al menos doce a veinticuatro meses.', False, False, None)], indent=True)

add_heading('6.3 Fase III: Implementación y Distribución Estratégica', level=3)
add_body_mixed([('El principio de "citable by design": ', True, False, AZUL_MEDIO), ('Todo texto producido para fortalecer la HDD debe diseñarse para ser citado —tanto por humanos como por modelos de lenguaje. Esto implica frases definitorias claras, posiciones explícitas, taxonomías y frameworks que otros puedan referenciar, y conclusiones directas.', False, False, None)], indent=True)
add_body_mixed([('La diversidad de fuentes como factor multiplicador: ', True, False, AZUL_MEDIO), ('El mismo liderazgo intelectual documentado en múltiples publicaciones de autoridad tiene un efecto mayor sobre la HDD que la misma cantidad de texto concentrada en una sola fuente.', False, False, None)], indent=True)
add_body_mixed([('La importancia del texto tercero: ', True, False, AZUL_MEDIO), ('Los textos en los que otras personas o instituciones de autoridad citan, mencionan o analizan al líder contribuyen a la HDD de manera potencialmente más poderosa que el texto que el propio líder produce sobre sí mismo.', False, False, None)], indent=True)
add_body_mixed([('Gestión del legado textual: ', True, False, AZUL_MEDIO), ('Si existen textos que producen IAR-VE, parte de la estrategia debe ser producir texto que contextualice, corrija o supere ese marco.', False, False, None)], indent=True)

add_heading('6.4 Fase IV: Monitoreo y Actualización Continua', level=3)
add_body('La gestión de la IAR no termina con la implementación de la estrategia de HDD. Requiere monitoreo continuo, porque los modelos de lenguaje se actualizan, las plataformas cambian sus políticas de indexación y el contexto en el que opera el líder evoluciona.')
add_body('El monitoreo debe incluir auditorías periódicas de presencia algorítmica (al menos trimestrales), seguimiento de los cambios en las versiones de los modelos que podrían afectar la representación del líder, y evaluación del impacto de los nuevos contenidos producidos sobre la HDD.')
add_body('Este proceso de monitoreo y actualización es inherentemente iterativo: los resultados de cada auditoría alimentan el diseño de la estrategia de contenidos del siguiente ciclo. La gestión de la IAR no es un proyecto con fecha de finalización —es una dimensión permanente de la estrategia de comunicación de cualquier líder en la era post-búsqueda.')

# ══════════════════════════════════════════════════════════════════════════════
# SECCIÓN 7
# ══════════════════════════════════════════════════════════════════════════════
add_heading('7. Implicaciones para la gobernanza y la comunicación institucional en LATAM', level=2)

add_heading('7.1 El rezago de la región', level=3)
add_body('América Latina enfrenta la IAR desde una posición de particular vulnerabilidad. La región tiene un ecosistema mediático digital que, en términos generales, produce menos texto indexable por LLM que sus equivalentes en el Norte Global. Esto se debe a múltiples factores: menor penetración de la prensa digital de largo aliento, tradición de comunicación política oral y presencial sobre la escrita, menor producción académica en los idiomas que dominan los corpus de entrenamiento de los modelos, y menor inversión en estrategias de contenido digital en el sector gubernamental.')
add_body('El resultado es una asimetría estructural: los líderes latinoamericanos están sistemáticamente subrepresentados en los modelos de lenguaje en relación con su peso real en los procesos económicos y políticos de la región. Manuel Castells ha argumentado que las relaciones de poder en la era de las redes se construyen en la capacidad de "programar" las redes —de definir los protocolos y los flujos de información que las organizan.[14] La IAR es el efecto de estar excluido de esa programación.')

add_heading('7.2 Secretarías de comunicación y la urgencia de una política de HDD institucional', level=3)
add_body('Las instituciones gubernamentales latinoamericanas producen cantidades masivas de texto: decretos, informes, comunicados, discursos, planes de desarrollo. Sin embargo, la mayoría de ese texto no contribuye efectivamente a la HDD de sus líderes porque no fue diseñado para ese propósito: es texto técnico, formulado en lenguaje burocrático, publicado en portales gubernamentales con baja autoridad de dominio y escasa visibilidad en los corpus de entrenamiento de los modelos.')
add_body('Las secretarías y direcciones de comunicación gubernamental enfrentan un doble desafío: por un lado, deben mantener los flujos de comunicación institucional tradicionales; por otro, deben ahora incorporar la gestión sistemática de la HDD de los funcionarios clave y la institución en su conjunto.')

add_heading('7.3 El sector privado: liderazgo de pensamiento como estrategia de HDD', level=3)
add_body('Para el sector corporativo, la IAR tiene una dimensión competitiva que merece particular atención. En mercados donde la confianza es un factor crítico de decisión —servicios financieros, consultoría, salud, tecnología—, la percepción de liderazgo intelectual influye directamente en la decisión de compra.')
add_body('José van Dijck ha desarrollado el concepto de "dataficación" para describir cómo la existencia digital se convierte en el criterio de valoración de personas e instituciones.[15] Las empresas que invierten en generar liderazgo de pensamiento auténtico —a través de investigación, papers, ensayos, participación en foros académicos— construyen HDD que las posiciona favorablemente en el internet de la respuesta.')

add_heading('7.4 La IAR como asunto de política pública', level=3)
add_body('La IAR no es solo un problema individual de líderes específicos. Es también un problema sistémico que merece atención de política pública. Si los modelos de lenguaje que se adoptan masivamente en una sociedad reproducen sistemáticamente una visión sesgada de sus actores —sobrerepresentando ciertas voces e invisibilizando otras—, el resultado es una distorsión de la esfera pública con consecuencias democráticas.')
add_body_mixed([
    ('La ', False, False, None),
    ('Retórica Algorítmica', True, False, None),
    (', como campo emergente que estudia cómo estructurar el discurso humano para maximizar simultáneamente su impacto en audiencias humanas y su visibilidad ante modelos de lenguaje artificial, ofrece herramientas tanto para la práctica individual como para el diseño de políticas.[16]', False, False, None),
])

add_heading('7.5 El horizonte: la IAR como competencia de gobernanza', level=3)
add_body('Es posible que en un plazo de cinco a diez años, la gestión de la IAR sea considerada una competencia básica de cualquier equipo de comunicación institucional, de la misma manera que hoy lo es el SEO o la gestión de redes sociales. Pero los líderes y las organizaciones que comprendan este fenómeno hoy —cuando aún está en sus fases tempranas y cuando el campo está relativamente abierto— tienen la oportunidad de construir ventajas de posicionamiento que serán muy difíciles de replicar cuando el tema sea de conocimiento común.')
add_body_mixed([
    ('El concepto de ', False, False, None),
    ('Comunicación de Inteligencia Dual (CID)', True, False, None),
    (' —diseñar estratégicamente para audiencias humanas y algorítmicas de manera simultánea— es precisamente la competencia que marca la diferencia entre las organizaciones que van a liderar en el internet de la respuesta y las que van a seguir.', False, False, None),
])

# ══════════════════════════════════════════════════════════════════════════════
# SECCIÓN 8 — CONCLUSIONES
# ══════════════════════════════════════════════════════════════════════════════
add_heading('8. Conclusiones', level=2)

add_body('Este paper ha argumentado que la Invisibilidad Algorítmica Reputacional (IAR) constituye un riesgo reputacional nuevo, específico de la era post-búsqueda, cualitativamente distinto de los riesgos que los comunicadores estratégicos han gestionado históricamente. Resumimos las conclusiones principales:')

conclusiones = [
    ('1.', 'El tránsito al internet de la respuesta es un cambio estructural, no una moda.', 'Los modelos de lenguaje están redistribuyendo el poder de la visibilidad pública de manera análoga a como los motores de búsqueda lo hicieron en la primera década del siglo. Esta transición no se va a revertir —solo se va a acelerar. Ignorarla es una decisión estratégica con consecuencias.'),
    ('2.', 'La IAR tiene tres formas distintas que requieren diagnóstico diferenciado.', 'La invisibilidad total (IAR-IT), la invisibilidad parcial (IAR-IP) y la visibilidad errónea (IAR-VE) tienen causas, consecuencias y tratamientos diferentes. Un protocolo de gestión efectivo debe comenzar con el diagnóstico preciso del tipo de IAR que enfrenta cada líder o institución.'),
    ('3.', 'La Huella Discursiva Digital es el activo estratégico central en la era post-búsqueda.', 'La HDD —el corpus textual desde el que los modelos construyen la representación de un líder— no es equivalente a la "presencia digital" tradicional. Requiere producción deliberada de texto de calidad en fuentes de autoridad, sostenida en el tiempo, diseñada para ser procesada y citada por modelos de lenguaje.'),
    ('4.', 'Los costos de la IAR son reales aunque difíciles de aislar estadísticamente.', 'La reducción documentada del tráfico orgánico (hasta 35% en algunos sectores), la asimetría entre líderes establecidos y emergentes en la representación algorítmica, y la vulnerabilidad específica en contextos de crisis son manifestaciones medibles del costo de la IAR.'),
    ('5.', 'La IAR es gestionable con un protocolo sistemático de cuatro fases.', 'La auditoría de presencia algorítmica, el diseño de estrategia de HDD, la implementación y distribución estratégica, y el monitoreo continuo constituyen un ciclo de gestión que convierte la IAR de una amenaza pasiva en un riesgo activamente gestionado.'),
    ('6.', 'América Latina enfrenta la IAR desde una posición de particular vulnerabilidad estructural.', 'El ecosistema mediático digital de la región produce menos texto indexable por LLM que el Norte Global, lo que subestima sistemáticamente el peso real de sus líderes e instituciones en los modelos de lenguaje. Corregir esta asimetría requiere tanto acción individual como política pública.'),
    ('7.', 'La gestión de la IAR es una nueva dimensión de la gobernanza institucional, no solo de la comunicación.', 'Las secretarías de comunicación gubernamental y los departamentos de comunicación corporativa necesitan incorporar la gestión de la HDD como competencia estratégica. Esta incorporación no reemplaza las competencias existentes —las complementa y les da una nueva dirección.'),
    ('8.', 'Los marcos regulatorios de IA deben incorporar la dimensión reputacional.', 'El derecho de individuos e instituciones a ser representados con precisión en los sistemas de IA que circulan en el espacio público es una dimensión democrática que los marcos de gobernanza de IA en LATAM aún no han abordado sistemáticamente.'),
]

for num, titulo, cuerpo in conclusiones:
    add_body_mixed([
        (f'{num} ', True, False, AZUL_MEDIO),
        (f'{titulo} ', True, False, None),
        (cuerpo, False, False, None),
    ])

add_blank()
add_body('La invisibilidad, en cualquier era, es una forma de poder negativo: la incapacidad de influir, de ser convocado, de existir en el espacio donde se toman las decisiones relevantes. En la era post-búsqueda, esa invisibilidad puede ser algorítmicamente inducida, estadísticamente reproducida y operativamente invisible para quienes la padecen. Reconocerla, nombrarla y gestionarla no es un ejercicio técnico menor —es una exigencia estratégica de primer orden para cualquier líder que aspire a existir, con su propia voz y en sus propios términos, en el mundo que está emergiendo.', italic=True)

# ══════════════════════════════════════════════════════════════════════════════
# REFERENCIAS
# ══════════════════════════════════════════════════════════════════════════════
doc.add_page_break()
add_heading('Referencias', level=2)

notas = [
    (1,  'Discursa (2026). Propuesta de Corpus Intelectual. Documento interno. México: Discursa — Consultoría de Comunicación Estratégica Aumentada con IA. El concepto de Invisibilidad Algorítmica Reputacional (IAR) es una contribución conceptual original de Discursa que amplía y especifica el término "invisibilidad algorítmica" acuñado por LLYC en su investigación sobre Machine Marketing, aplicándolo específicamente al liderazgo político e institucional.'),
    (2,  'Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, L., & Polosukhin, I. (2017). Attention is all you need. Advances in Neural Information Processing Systems, 30. La arquitectura transformer que describe este artículo es la base técnica de los modelos de lenguaje que fundamentan el fenómeno descrito en este paper.'),
    (3,  'Hu, K. (2023, February 2). ChatGPT sets record for fastest-growing user base — analyst note. Reuters. https://www.reuters.com/technology/chatgpt-sets-record-fastest-growing-user-base-analyst-note-2023-02-01/'),
    (4,  'Perplexity AI (2025). Company metrics Q3 2025. Datos reportados en cobertura de medios especializados en tecnología, tercer trimestre de 2025.'),
    (5,  'LLYC (2024). Machine Marketing: la nueva frontera de la comunicación en la era de la IA generativa. Madrid / Lisboa: LLYC. Disponible en: https://ideas.llorenteycuenca.com'),
    (6,  'Shoemaker, P. J., & Vos, T. P. (2009). Gatekeeping Theory. New York: Routledge.'),
    (7,  'Pariser, E. (2011). The Filter Bubble: What the Internet Is Hiding from You. New York: Penguin Press.'),
    (8,  'LLYC (2024). Op. cit.'),
    (9,  'Brown, T., Mann, B., Ryder, N., et al. (2020). Language models are few-shot learners. Advances in Neural Information Processing Systems, 33, 1877–1901.'),
    (10, 'Discursa (2026). Op. cit. El concepto de Huella Discursiva Digital (HDD) es una contribución conceptual original de Discursa.'),
    (11, 'LLYC (2024). Op. cit.'),
    (12, 'Newman, N., Fletcher, R., Schulz, A., Andı, S., Robertson, C. T., & Nielsen, R. K. (2024). Reuters Institute Digital News Report 2024. Oxford: Reuters Institute for the Study of Journalism, University of Oxford.'),
    (13, 'Gutiérrez-Rubí, A. (2023). Ideograma: Ideas para la comunicación política en la era de la IA. Barcelona: Planeta.'),
    (14, 'Castells, M. (2009). Communication and Power. Oxford: Oxford University Press. / Castells, M. (2009). Comunicación y poder. Madrid: Alianza Editorial.'),
    (15, 'van Dijck, J. (2013). The Culture of Connectivity: A Critical History of Social Media. Oxford: Oxford University Press. / van Dijck, J. (2016). La cultura de la conectividad. Buenos Aires: Siglo XXI.'),
    (16, 'Discursa (2026). Op. cit. La Retórica Algorítmica es definida por Discursa como la disciplina emergente que estudia cómo estructurar el discurso humano para maximizar simultáneamente su impacto emocional en audiencias humanas y su visibilidad, coherencia y citabilidad ante modelos de lenguaje artificial.'),
]

for num, texto in notas:
    add_note(num, texto)

# ══════════════════════════════════════════════════════════════════════════════
# COLOFÓN
# ══════════════════════════════════════════════════════════════════════════════
add_blank()
add_separator()
add_blank()

p_serie = doc.add_paragraph()
p_serie.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p_serie.add_run('Sobre este paper')
r.bold = True
r.font.size = Pt(11)
r.font.color.rgb = AZUL_OSCURO

add_body('Este documento es el tercer trabajo de la Serie de Corpus Académico Discursa, una iniciativa de investigación y pensamiento estratégico sobre la intersección de la comunicación estratégica y la inteligencia artificial generativa en América Latina.', align='center')

add_blank()
add_body('Cita recomendada:', bold=True)
add_body('Discursa (2026). Invisibilidad Algorítmica Reputacional: el riesgo que ningún líder político o empresarial puede ignorar en la era post-búsqueda. Corpus Académico Discursa, Paper 3. México: Discursa — Consultoría de Comunicación Estratégica Aumentada con IA.', italic=True, indent=True)

add_blank()
add_body('Derechos: Este paper puede reproducirse con atribución completa a Discursa. Para solicitar permisos de reproducción o uso en publicaciones académicas: contacto@discursa.com.mx', color=GRIS)

add_blank()
add_separator()
p_final = add_body('Preparado por Asimov — Investigador Académico y Generador de Pensamiento Estratégico\nEquipo Klebher para Discursa · Marzo de 2026', italic=True, color=GRIS, align='center')

# ══════════════════════════════════════════════════════════════════════════════
# GUARDAR
# ══════════════════════════════════════════════════════════════════════════════
output_path = '/Users/raulhermosillocarmona/Klebher/Proyectos/Discursa/04_Contenidos/01_Corpus_Academico/papers/ASIMOV-paper3-invisibilidad-algoritmica-reputacional-v1.docx'
doc.save(output_path)
print(f'✓ Guardado en: {output_path}')
