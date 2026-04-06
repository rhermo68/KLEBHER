# Prompt para v0.dev — Home de Discursa
**Uso:** Pegar este prompt en v0.dev para generar la página de inicio

---

## PROMPT

Build a complete, modern landing page for "Discursa", a strategic communication consultancy that combines human expertise with generative AI for Latin American governments and corporations.

### Brand
- Name: Discursa
- Tagline: "El poder de la palabra. Aumentado."
- Language: Spanish (Latin American)

### Color palette
- Background: #F8F7F4 (off-white)
- Dark / text: #0D1F35 (deep navy)
- Primary accent: #1A6CFF (electric blue)
- Secondary accent: #C9922A (amber gold)
- Alternate sections bg: #F0EEE9 (smoke gray)

### Typography
- Headlines: Fraunces (serif, variable weight) — import from Google Fonts
- Body + UI: DM Sans
- Data / accents: DM Mono

### Visual concept
Editorial "living document" aesthetic. Typography as the protagonist. Generous whitespace. No stock photos. Clean linear icons. Section dividers using large impactful quotes.

---

### PAGE STRUCTURE

#### 1. NAVIGATION
- Logo: "Discursa" in Fraunces, #0D1F35
- Nav links: Servicios / Método / Casos / Agencia / Contacto
- CTA button: "Hablar con Discursa" — solid #1A6CFF, white text
- Sticky, minimal, no shadow

#### 2. HERO SECTION
- Full viewport height
- Background: gradient from #0D1F35 to #000000, subtle texture
- Headline (large, Fraunces, white, ~72px):
  "En la era de la IA, los que no se hacen escuchar, desaparecen."
- Subheadline (DM Sans, #d0d8e0, ~20px, max-width 600px):
  "Discursa combina la inteligencia humana con la potencia de la IA generativa para que su voz lidere la conversación pública."
- Two CTAs side by side:
  - Primary: "Conocer los servicios" — solid #1A6CFF button
  - Secondary: "Hablar con Discursa" — ghost button, white border
- Bottom of hero: small stat bar with 3 items in DM Mono:
  "+15 años de experiencia" | "5 servicios especializados" | "Gobiernos y corporativos en LATAM"

#### 3. POSITIONING STATEMENT SECTION
- Background: #F8F7F4
- Large editorial quote centered, Fraunces italic, #0D1F35:
  "Ya no somos redactores. Somos arquitectos de identidades y estrategas de la visibilidad algorítmica."
- Below: small label in DM Sans uppercase tracking: "LA NUEVA COMUNICACIÓN ESTRATÉGICA"

#### 4. SERVICES SECTION
- Background: #F0EEE9
- Section title: "Nuestros servicios" in Fraunces
- 5 service cards in a 2-column grid (last one centered):
  Each card:
  - Linear icon (stroke, #1A6CFF, 40px)
  - Service name in Fraunces medium
  - 2-line description in DM Sans
  - "Ver más →" link in #C9922A

  Services:
  1. Icon: microphone — "Speechwriting Aumentado" — "Discursos que capturan la voz única del líder, potenciados por flujos de trabajo agénticos."
  2. Icon: search/algorithm — "Visibilidad Algorítmica (AEO)" — "Sea la respuesta que los modelos de IA entregan, no un enlace más."
  3. Icon: layers/identity — "Identidades Digitales" — "Portavoces sintéticos y contenido híbrido que escala sin perder autenticidad."
  4. Icon: shield/crisis — "Prevención de Crisis Reputacionales" — "Escucha social en tiempo real y protocolos de respuesta ante desinformación."
  5. Icon: presentation/coaching — "Coaching de Oratoria con IA" — "Análisis objetivo de métricas del discurso más mentoría estratégica humana."

#### 5. HOW IT WORKS SECTION
- Background: #0D1F35 (dark)
- Title in Fraunces white: "El método Discursa"
- 3-step horizontal flow with connecting line:
  Step 1 — number "01" in DM Mono #C9922A
  Title: "Diagnóstico estratégico"
  Description: "Analizamos la voz, la huella digital y los objetivos comunicacionales del cliente."

  Step 2 — "02"
  Title: "Arquitectura agéntica"
  Description: "Diseñamos el flujo de trabajo con IA generativa adaptado al contexto y la audiencia."

  Step 3 — "03"
  Title: "Supervisión humana"
  Description: "Expertos en comunicación estratégica revisan, afinan y validan cada entregable."

#### 6. SOCIAL PROOF / CLIENTS SECTION
- Background: #F8F7F4
- Title: "Diseñado para quienes ejercen el poder"
- Two columns: Gobierno | Corporativo
- Under each: 3 bullet points describing use cases
  Gobierno: Jefes de Estado y ministros / Agencias de comunicación gubernamental / Campañas políticas y electorales
  Corporativo: CEOs y directivos C-suite / Áreas de comunicación corporativa / Gestión de reputación y crisis

#### 7. CTA FINAL SECTION
- Background: #1A6CFF
- Large Fraunces white headline: "Su voz merece ser escuchada. Por personas. Y por algoritmos."
- Subtext DM Sans white: "Hablemos sobre su estrategia de comunicación."
- Button: white background, #1A6CFF text: "Agendar una consulta"

#### 8. FOOTER
- Background: #0D1F35
- Logo "Discursa" in Fraunces white
- Tagline: "El poder de la palabra. Aumentado."
- Links: Servicios / Método / Casos / Agencia / Contacto / Política de privacidad
- Copyright: © 2026 Discursa. Todos los derechos reservados.
- Social icons: LinkedIn (primary channel)

---

### TECHNICAL REQUIREMENTS
- React + Tailwind CSS
- Fully responsive (mobile-first)
- Smooth scroll behavior
- Hover states on all interactive elements
- Import Fraunces and DM Sans from Google Fonts
- Use lucide-react for icons
- Animations: subtle fade-in on scroll for sections
