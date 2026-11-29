# Tareas: Skills de apoyo de Sencif

Las tareas siguen el [plan de trabajo](skills-de-apoyo-sencif.plan.md) y el alcance de [REQ-005](../../project-definition.md#req-005). Cada tarea se completará cuando su implementación y sus diagramas PlantUML y SVG estén generados y verificados.

<a id="t-001"></a>
## T-001 — Crear la guía bilingüe de las cinco skills

**Casos de uso:** [UC-001](skills-de-apoyo-sencif.plan.md#uc-001), [UC-002](skills-de-apoyo-sencif.plan.md#uc-002).

- [x] Crear las páginas inglesa y española con descripciones verificables, límites de invocación, opcionalidad, capacidades actuales y distinción entre documentation y trace.
- [x] Documentar los componentes y elementos implementados y generar y verificar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos:**

- Guía pública:
  - [docs/skills.html](../../../docs/skills.html) — contenido inglés, secciones y metadatos; sin operaciones públicas.
  - [docs/es/skills.html](../../../docs/es/skills.html) — contenido español equivalente, secciones y metadatos; sin operaciones públicas.
- Recursos compartidos:
  - [docs/assets/site.css](../../../docs/assets/site.css) — cuadrícula adaptable y tarjetas de skills; sin operaciones públicas.
  - [docs/assets/language-switcher.js](../../../docs/assets/language-switcher.js) — listener interno de clic que conserva el fragmento; no exporta operaciones públicas.
- Fuentes de contenido contrastadas:
  - [project-definition/SKILL.md](../../skills/project-definition/SKILL.md), [environment/SKILL.md](../../skills/environment/SKILL.md), [intention/SKILL.md](../../skills/intention/SKILL.md), [documentation/SKILL.md](../../skills/documentation/SKILL.md) y [trace/SKILL.md](../../skills/trace/SKILL.md).

**Diagramas:**

- Componentes: [PlantUML](artifacts/T-001-components.puml) y [SVG](artifacts/T-001-components.svg).
- Secuencia: [PlantUML](artifacts/T-001-sequence.puml) y [SVG](artifacts/T-001-sequence.svg).

<a id="t-002"></a>
## T-002 — Integrar la guía en la navegación del sitio

**Casos de uso:** [UC-001](skills-de-apoyo-sencif.plan.md#uc-001), [UC-003](skills-de-apoyo-sencif.plan.md#uc-003).

- [x] Enlazar la guía desde las navegaciones de escritorio y móvil de las páginas existentes y desde las tarjetas de las dos portadas; eliminar el estado pendiente de Skills.
- [x] Documentar los componentes y elementos implementados y generar y verificar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos:**

- Páginas inglesas:
  - [docs/index.html](../../../docs/index.html) — navegación de escritorio y móvil y tarjeta de la guía; sin operaciones públicas.
  - [docs/how-it-works.html](../../../docs/how-it-works.html) y [docs/structure.html](../../../docs/structure.html) — enlaces de navegación de escritorio y móvil; sin operaciones públicas.
- Páginas españolas:
  - [docs/es/index.html](../../../docs/es/index.html) — navegación de escritorio y móvil y tarjeta localizada de la guía; sin operaciones públicas.
  - [docs/es/como-funciona.html](../../../docs/es/como-funciona.html) y [docs/es/estructura.html](../../../docs/es/estructura.html) — enlaces de navegación de escritorio y móvil; sin operaciones públicas.
- Destinos y estilo compartido:
  - [docs/skills.html](../../../docs/skills.html) y [docs/es/skills.html](../../../docs/es/skills.html) — destinos bilingües de los enlaces de navegación; sin operaciones públicas.
  - [docs/assets/site.css](../../../docs/assets/site.css) — estilos existentes de los enlaces de navegación y del menú móvil; sin operaciones públicas.

**Diagramas:**

- Componentes: [PlantUML](artifacts/T-002-components.puml) y [SVG](artifacts/T-002-components.svg).
- Secuencia: [PlantUML](artifacts/T-002-sequence.puml) y [SVG](artifacts/T-002-sequence.svg).

<a id="t-003"></a>
## T-003 — Validar contenido, navegación y artefactos

**Casos de uso:** [UC-001](skills-de-apoyo-sencif.plan.md#uc-001), [UC-002](skills-de-apoyo-sencif.plan.md#uc-002), [UC-003](skills-de-apoyo-sencif.plan.md#uc-003).

- [x] Contrastar las cinco skills con sus fuentes; comprobar los criterios de éxito, enlaces, equivalencia bilingüe, teclado, rutas y diseño adaptable; registrar límites de herramientas.
- [x] Documentar los elementos verificados y generar y verificar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos:**

- Páginas y recursos verificados:
  - [docs/skills.html](../../../docs/skills.html) y [docs/es/skills.html](../../../docs/es/skills.html) — contenido, metadatos, secciones, rutas y equivalencia bilingüe; sin operaciones públicas.
  - [docs/index.html](../../../docs/index.html), [docs/how-it-works.html](../../../docs/how-it-works.html), [docs/structure.html](../../../docs/structure.html), [docs/es/index.html](../../../docs/es/index.html), [docs/es/como-funciona.html](../../../docs/es/como-funciona.html) y [docs/es/estructura.html](../../../docs/es/estructura.html) — navegación, tarjetas y destinos internos comprobados; sin operaciones públicas.
  - [docs/assets/site.css](../../../docs/assets/site.css) — cuadrícula, adaptación y ausencia de desbordamiento horizontal comprobadas; sin operaciones públicas.
  - [docs/assets/language-switcher.js](../../../docs/assets/language-switcher.js) — cambio bidireccional de idioma y conservación de fragmentos comprobados; listener interno, sin operaciones exportadas.
  - [evidencia Playwright](artifacts/browser-validation.json), capturas de [escritorio](artifacts/skills-desktop-en.png) y [móvil](artifacts/skills-mobile-es.png).

**Diagramas:**

- Componentes: [PlantUML](artifacts/T-003-components.puml) y [SVG](artifacts/T-003-components.svg).
- Secuencia: [PlantUML](artifacts/T-003-sequence.puml) y [SVG](artifacts/T-003-sequence.svg).
