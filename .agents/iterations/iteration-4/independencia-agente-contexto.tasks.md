# Tareas: Independencia del agente y del contexto conversacional

Las tareas siguen el [plan de trabajo](independencia-agente-contexto.plan.md) y el alcance de [REQ-009](../../project-definition.md#req-009). Cada tarea se completará cuando su implementación y sus diagramas PlantUML y SVG estén generados y verificados.

<a id="t-001"></a>
## T-001 — Destacar ambos principios en las portadas bilingües

**Casos de uso:** [UC-001](independencia-agente-contexto.plan.md#uc-001), [UC-004](independencia-agente-contexto.plan.md#uc-004).

- [x] Actualizar las portadas inglesa y española, sus tarjetas de principios, la llamada principal y el escenario visual según los mockups aprobados, con enlaces a las guías especializadas.
- [x] Documentar los componentes y elementos implementados y generar y verificar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos:**

- Portadas y escenario:
  - [docs/index.html](../../../docs/index.html) y [docs/es/index.html](../../../docs/es/index.html) — llamada principal, tarjetas de principios, sección ilustrativa de sesiones y enlaces a las guías; sin operaciones públicas.
  - [docs/assets/site.css](../../../docs/assets/site.css) — estilos adaptables de las tarjetas y del diagrama visual; sin operaciones públicas.
  - [docs/assets/language-switcher.js](../../../docs/assets/language-switcher.js) — listener interno de clic para cambiar el idioma conservando el fragmento; no exporta operaciones públicas.

**Diagramas:**

- Componentes: [PlantUML](artifacts/T-001-components.puml) y [SVG](artifacts/T-001-components.svg).
- Secuencia: [PlantUML](artifacts/T-001-sequence.puml) y [SVG](artifacts/T-001-sequence.svg).

<a id="t-002"></a>
## T-002 — Añadir explicaciones y diagramas a las guías existentes

**Casos de uso:** [UC-002](independencia-agente-contexto.plan.md#uc-002), [UC-003](independencia-agente-contexto.plan.md#uc-003), [UC-004](independencia-agente-contexto.plan.md#uc-004).

- [x] Añadir la explicación condicionada de independencia del agente a las guías del ciclo y la explicación con ejemplo real seleccionado de continuidad entre sesiones a las guías documentales, con contenido y diagramas equivalentes en ambos idiomas.
- [x] Documentar los componentes y elementos implementados y generar y verificar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos:**

- Guías del ciclo de trabajo:
  - [docs/how-it-works.html](../../../docs/how-it-works.html) y [docs/es/como-funciona.html](../../../docs/es/como-funciona.html) — explicación condicionada y diagrama de independencia del agente; sin operaciones públicas.
- Guías de estructura documental:
  - [docs/structure.html](../../../docs/structure.html) y [docs/es/estructura.html](../../../docs/es/estructura.html) — explicación de recuperación selectiva, diagrama y extractos de la traza real e ilustrativa; sin operaciones públicas.
- Recursos compartidos:
  - [docs/assets/site.css](../../../docs/assets/site.css) — estilos accesibles y adaptables de las explicaciones y diagramas; sin operaciones públicas.
  - [docs/assets/language-switcher.js](../../../docs/assets/language-switcher.js) — listener interno de clic para cambiar el idioma conservando el fragmento; no exporta operaciones públicas.

**Diagramas:**

- Componentes: [PlantUML](artifacts/T-002-components.puml) y [SVG](artifacts/T-002-components.svg).
- Secuencia: [PlantUML](artifacts/T-002-sequence.puml) y [SVG](artifacts/T-002-sequence.svg).

<a id="t-003"></a>
## T-003 — Validar las páginas, los diagramas y la trazabilidad

**Casos de uso:** [UC-001](independencia-agente-contexto.plan.md#uc-001), [UC-002](independencia-agente-contexto.plan.md#uc-002), [UC-003](independencia-agente-contexto.plan.md#uc-003), [UC-004](independencia-agente-contexto.plan.md#uc-004).

- [x] Contrastar contenido, traza real e ilustrativa, idiomas, enlaces, teclado, recursos, metadatos, adaptabilidad y anchuras; ejecutar las comprobaciones viables y registrar los límites reales del entorno.
- [x] Documentar los elementos verificados y generar y verificar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos:**

- Páginas y recursos comprobados:
  - [docs/index.html](../../../docs/index.html), [docs/es/index.html](../../../docs/es/index.html), [docs/how-it-works.html](../../../docs/how-it-works.html), [docs/es/como-funciona.html](../../../docs/es/como-funciona.html), [docs/structure.html](../../../docs/structure.html) y [docs/es/estructura.html](../../../docs/es/estructura.html) — rutas, contenido, metadatos, idioma, anclas y navegación comprobados; sin operaciones públicas.
  - [docs/assets/site.css](../../../docs/assets/site.css) — desbordamiento y presentación comprobados en diez anchuras; sin operaciones públicas.
  - [docs/assets/language-switcher.js](../../../docs/assets/language-switcher.js) — cambio bidireccional de idioma y conservación del fragmento comprobados; no exporta operaciones públicas.
  - [evidencia Playwright](artifacts/browser-validation.json), capturas de [escritorio](artifacts/home-desktop-en.png) y [móvil](artifacts/home-mobile-es.png).

**Diagramas:**

- Componentes: [PlantUML](artifacts/T-003-components.puml) y [SVG](artifacts/T-003-components.svg).
- Secuencia: [PlantUML](artifacts/T-003-sequence.puml) y [SVG](artifacts/T-003-sequence.svg).
