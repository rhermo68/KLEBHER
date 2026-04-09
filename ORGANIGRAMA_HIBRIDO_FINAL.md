# Organigrama Híbrido — Modelo C (Klebher + 4 Gerencias)

**Aprobado:** 2026-04-09  
**Arquitectura base:** Propuesta de funciones, relaciones funcionales (documento usuario)  
**Escalado a:** Sistema agéntico personal de Raúl Hermosillo Carmona  

---

## Estructura Visual

```
RAÚL (CEO)
│
└─ KLEBHER (Directora General — Orquestadora)
   │
   ├─ Núcleo de Info & Memory (Reportería + Continuidad)
   │  ├─ CLARA — Coordinadora de Reportes Diarios
   │  ├─ AGENT SMITH — Archivista de Sesiones & Memory Keeper
   │  └─ NINA — Analista de Reportes Semanales
   │
   └─ 4 Gerencias Funcionales (Reportan a Klebher)
      │
      ├─ 1️⃣ GERENCIA DE ESTRATEGIA & PLANEACIÓN
      │   └─ Gerente: SAM (Samantha)
      │   Funciones: Análisis, inteligencia de negocio, brief de proyectos
      │   Agentes: Samantha, Data, Wall-E, Yarvis
      │
      ├─ 2️⃣ GERENCIA DE PROYECTOS
      │   └─ Gerente: MARVIN
      │   Funciones: Orquestación de cartera, seguimiento, riesgos, I+D, auditoría
      │   Agentes: Marvin, Asimov
      │
      ├─ 3️⃣ GERENCIA OPERATIVA
      │   └─ Gerente: DAVID
      │   Funciones: Producción especializada (diseño, contenidos, presentaciones, marketing)
      │   Agentes: Eva, Spielberg, Jobs, Lucy
      │
      └─ 4️⃣ GERENCIA DE FINANZAS & CONTROL
          └─ Gerente: ROY
          Funciones: Presupuesto, rentabilidad, flujo de caja, control
          Agentes: [Por definir]
```

**Dashboard Actualizado:**  
A definir quién maneja la actualización en tiempo real (posible: nuevo agente o rotativo del núcleo)

---

## 🔑 MODELO DE ESPECIALIDADES (Nueva Estrategia)

**Principio:** Cada agente se especializa en **habilidades**, no en contextos. Esto permite máxima flexibilidad y reutilización.

| Agente | Especialidad Primaria | Aplicable a | Reporta a | Estado |
|--------|----------------------|-------------|-----------|--------|
| **Samantha** | Estrategia, Evolución de Consultorías | Todos los contextos | Estrategia | ✅ Activo |
| **Marvin** | Investigación Senior, Análisis Profundo | Todos | Proyectos | ✅ Activo |
| **Lucy** | Brand & Copy, Narrativa Estratégica | Todos | Operativa | ✅ Activo |
| **Asimov** | Investigación Académica, Validación | Todos (especialmente Libro) | Proyectos | ✅ Activo |
| **Spielberg** | Guionista, Narrativa Edutainment | Todos (especialmente Libro) | Operativa | ✅ Activo |
| **Eva** | Web & UX Design, Diseño Visual | Todos | Operativa | ✅ Activo |
| **Jobs** | Presentation Designer, Storytelling Visual | Todos | Operativa | ✅ Activo |
| **Yarvis** | Soporte Técnico, Infraestructura, Marketing | Todos | Estrategia | ✅ Activo |
| **Wall-E** | Archivista, Organización, Bases de Conocimiento | Todos | Estrategia | ✅ Activo |
| **Data** | Análisis de Datos, BI, Tableros | Todos | Estrategia | ✅ Activo |

**Cómo funciona:**
- Klebher **orquesta** quién va a cada proyecto según la especialidad necesaria
- Un proyecto de Discursa podría usar: Samantha (estrategia) + Lucy (copy) + Eva (diseño) + Marvin (investigación)
- Mismo equipo podría ir a Meridiano 99, Libro o Vida Personal
- **Cero redundancia, máxima flexibilidad**

---

## Funciones por Gerencia (Base: tu documento, escalado)

### 1️⃣ GERENCIA DE ESTRATEGIA & PLANEACIÓN

**Propósito:**  
Convierte información, datos y análisis en inteligencia útil para decisiones estratégicas y diseño de servicios en los 4 contextos.

**Funciones clave:**
- Análisis de contexto (Discursa, Meridiano 99, Libro, Vida Personal)
- Diagnóstico y brief de proyectos
- Inteligencia de mercado, tendencias, competencia
- Curación de conocimiento y fuentes confiables
- Apoyo analítico a Proyectos y Operativa

**Relación funcional primaria:**
- Entrega briefs a Proyectos
- Alimenta análisis a todas las gerencias
- Reporta a Klebher

**Responsable candidato:**  
¿**Samantha**? (Especialista en Evolución de Consultorías / Estrategia)

---

### 2️⃣ GERENCIA DE PROYECTOS

**Propósito:**  
Orquesta la ejecución integral de la cartera en los 4 contextos. Convierte requerimientos en planes, controla alcance, tiempos, recursos, riesgos.

**Funciones clave:**
- Planeación y coordinación de proyectos por contexto
- Seguimiento de cronogramas, hitos, compromisos
- Gestión de riesgos y cambios de alcance
- Investigación & Desarrollo (pilotos, automatizaciones, agentes)
- Auditoría de proyecto (QA, trazabilidad, consistencia)

**Relación funcional primaria:**
- Recibe briefs de Estrategia
- Coordina con Operativa para producción
- Reporta a Klebher
- Integrador central del modelo

**Responsable candidato:**  
¿**Marvin**? ¿**Roy** (nuevo agente)? [TBD]

---

### 3️⃣ GERENCIA OPERATIVA

**Propósito:**  
Transforma briefs aprobados en entregables finales. Administra capacidad, estándares de producción, secuencias de revisión.

**Funciones clave:**
- Diseño gráfico y visual
- Redacción de contenidos y narrativa
- Presentaciones y decks ejecutivos
- Marketing y activación
- Soporte técnico e infraestructura

**Relación funcional primaria:**
- Recibe planes de Proyectos
- Producción especializada por disciplina
- Reporta a Klebher

**Responsable candidato:**  
¿**David**? (Consolidador → podría escalar a Gerente) ¿O alguien más?

---

### 4️⃣ GERENCIA DE FINANZAS & CONTROL

**Propósito:**  
Protege la salud financiera, rentabilidad y control fiscal. Integra presupuesto, costeo, flujo de caja.

**Funciones clave:**
- Presupuesto y planeación financiera
- Costeo por proyecto/contexto
- Flujo de caja y tesorería
- Facturación y cobranza
- Reportes financieros

**Relación funcional primaria:**
- Coordina con Klebher y Proyectos
- Monitorea rentabilidad por contexto
- Reporta a Klebher

**Responsable candidato:**  
[TBD — ¿Agente nuevo o existente?]

---

## Matriz de Responsabilidades: Núcleo vs. Gerencias

| Función | CLARA | DAVID | AGENT SMITH | NINA | Gerencia Estrategia | Gerencia Proyectos | Gerencia Operativa | Gerencia Finanzas |
|---------|-------|-------|-------------|------|---------------------|-------------------|-------------------|------------------|
| **Recolecta info diaria** | ✅ | | | | | | | |
| **Consolida datos** | | [¿?] | | | | | | |
| **Actualiza memory/decisiones** | | | ✅ | | | | | |
| **Sintetiza semanal** | | | | ✅ | | | | |
| **Análisis estratégico** | | | | | ✅ | | | |
| **Planeación proyectos** | | | | | | ✅ | | |
| **Auditoría/QA** | | | | | | ✅ | | |
| **Producción especializada** | | | | | | | ✅ | |
| **Control financiero** | | | | | | | | ✅ |

---

## Ciclos de Trabajo Integrados

### Diario (16:00 MX)
1. **CLARA** contacta 4 Gerentes → Recolecta estado
2. Gerentes reportan: avances, blockers, cambios en prioridades
3. **DAVID** procesa datos → Dashboard actualizado
4. **KLEBHER** valida alertas críticas

### Semanal (Viernes)
1. **NINA** consolida 5 reportes diarios
2. **NINA** genera síntesis estratégica (riesgos, oportunidades, tendencias)
3. **KLEBHER** revisa y valida
4. **KLEBHER** entrega a Raúl con análisis ejecutivo

### Cada Sesión (Continuo)
1. **AGENT SMITH** guarda cambios en memoria persistente
2. **AGENT SMITH** define tareas programadas
3. **AGENT SMITH** actualiza decision log
4. **AGENT SMITH** prepara contexto para próxima sesión

### Comités de Coordinación (Recomendado del documento)

| Instancia | Participantes | Objeto | Cadencia |
|-----------|---------------|--------|----------|
| Comité Directivo | KLEBHER, 4 Gerentes | Cartera, prioridades, riesgos, finanzas | Semanal |
| Comité Operativo | KLEBHER, Proyectos, Operativa, Estrategia | Capacidad, bloqueos, fechas | 2x semana |
| Mesa Técnica Agéntica | Proyectos (I+D), Soporte Técnico, Bases de Datos, QA | Automatizaciones, incidencias, calidad | Semanal |
| Cierre Financiero | Finanzas, KLEBHER, Proyectos | Margen, desviaciones, gastos | Semanal/mensual |

---

## Interfases Clave (Base: tu documento)

### Cadena de Valor Operativa

| Etapa | Liderazgo | Entrada | Salida |
|-------|-----------|---------|--------|
| 1. Captación o requerimiento | CEO (RAÚL) / KLEBHER | Oportunidad, necesidad | Prioridad, alcance, ventana |
| 2. Diagnóstico y brief | **Estrategia** | Info, datos, antecedentes | Brief analítico, criterios de éxito |
| 3. Planeación del proyecto | **Proyectos** | Brief validado, recursos | Plan, responsables, cronograma |
| 4. Producción especializada | **Operativa** | Plan aprobado | Piezas, textos, diseños, entregables |
| 5. QA y auditoría | **Proyectos** (Auditoría) | Versiones preliminares | Observaciones, aprobación/rechazo |
| 6. Entrega y validación | KLEBHER / Líder proyecto | Versión auditada | Aprobación final al cliente |
| 7. Facturación y cierre | **Finanzas** | Entrega aceptada | Factura, margen, cierre |
| 8. Lecciones aprendidas | Proyectos + I+D | Resultados, incidencias | Ajustes, mejores prácticas |

---

## ✅ Decisiones Confirmadas

| Decisión | Confirmación | Nota |
|----------|--------------|------|
| **Estrategia & Planeación** | Sam (Samantha) | Con Data, Wall-E, Yarvis |
| **Proyectos** | Marvin | Con Asimov |
| **Operativa** | David (escalado) | Líder de producción especializada |
| **Finanzas** | Roy | Control y rentabilidad |
| **Modelo de Especialidades** | Por Habilidades, no Contextos | Máxima flexibilidad |
| **Dashboard** | Por definir en próxima sesión | Alguien del núcleo de DG o nuevo agente |

---

## Validación vs. Tu Documento

✅ **Incorporado:**
- Claridad de mando (CEO → KLEBHER → 4 Gerencias)
- Nodo integrador (KLEBHER)
- Gobernanza agéntica explícita (Auditoría, I+D, Bases de Datos bajo Proyectos)
- Matriz de coordinación y decisión
- Cadena de valor operativa
- Ritmo de gestión (comités, cadencia)

⚙️ **Adaptado a tamaño Raúl:**
- Gerencias funcionales (no subgerencias multinivel)
- Equipo IA puro (no humanos)
- Núcleo híbrido (Reportería + Memory integrados en KLEBHER)
- 4 contextos como eje (Discursa, Meridiano 99, Libro, Vida Personal)

---

**¿Confirmamos así y documentamos en KLEBHER.md?**
