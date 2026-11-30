# Tareas: Instalación y primeros pasos con Sencif

Las tareas siguen el [plan de trabajo](instalacion-y-primeros-pasos.plan.md) y el alcance de [REQ-003](../../project-definition.md#req-003), con equivalencia bilingüe conforme a [REQ-007](../../project-definition.md#req-007). Una tarea se marcará como completada al terminar su implementación y generar y verificar sus diagramas PlantUML y SVG.

<a id="t-001"></a>
## T-001 — Crear la guía bilingüe de instalación y primeros pasos

**Casos de uso:** [UC-001](instalacion-y-primeros-pasos.plan.md#uc-001), [UC-002](instalacion-y-primeros-pasos.plan.md#uc-002), [UC-003](instalacion-y-primeros-pasos.plan.md#uc-003), [UC-004](instalacion-y-primeros-pasos.plan.md#uc-004).

- [x] Crear ambas páginas con pasos de incorporación, prerrequisitos, herramientas opcionales, licencia, marca, adaptación de ejemplos y configuración de la primera iteración, contrastados con las fuentes disponibles.
- [x] Presentar la primera iteración real de Sencif Web y enlazar los cuatro registros seleccionados indicando claramente su estado de acceso.
- [x] Documentar los elementos implementados y generar y verificar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos:**

- Guía inglesa: [docs/installation.html](../../../docs/installation.html) — página HTML estática, sin operaciones públicas.
- Guía española: [docs/es/instalacion.html](../../../docs/es/instalacion.html) — página HTML estática, sin operaciones públicas.
- Estilos compartidos: [docs/assets/site.css](../../../docs/assets/site.css) — reglas de presentación, sin operaciones públicas.
- Selector de idioma: [docs/assets/language-switcher.js](../../../docs/assets/language-switcher.js) — listener interno de clic que conserva el fragmento; no exporta operaciones públicas.
- Marca: [docs/assets/sencif-logo-dark.svg](../../../docs/assets/sencif-logo-dark.svg) y [docs/assets/favicon.ico](../../../docs/assets/favicon.ico).

**Diagramas:**

- Componentes: [PlantUML](artifacts/T-001-components.puml) y [SVG](artifacts/T-001-components.svg).
- Secuencia: [PlantUML](artifacts/T-001-sequence.puml) y [SVG](artifacts/T-001-sequence.svg).

<a id="t-002"></a>
## T-002 — Integrar la guía en la navegación y las portadas

**Casos de uso:** [UC-001](instalacion-y-primeros-pasos.plan.md#uc-001), [UC-004](instalacion-y-primeros-pasos.plan.md#uc-004).

- [x] Añadir la guía a los menús de escritorio y móvil de las páginas inglesa y española existentes y nuevas; activar las dos tarjetas de instalación de las portadas.
- [x] Documentar los elementos implementados y generar y verificar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos:**

- Páginas inglesas: [docs/index.html](../../../docs/index.html), [docs/how-it-works.html](../../../docs/how-it-works.html), [docs/structure.html](../../../docs/structure.html), [docs/skills.html](../../../docs/skills.html) y [docs/installation.html](../../../docs/installation.html) — enlaces de navegación y tarjeta; sin operaciones públicas.
- Páginas españolas: [docs/es/index.html](../../../docs/es/index.html), [docs/es/como-funciona.html](../../../docs/es/como-funciona.html), [docs/es/estructura.html](../../../docs/es/estructura.html), [docs/es/skills.html](../../../docs/es/skills.html) y [docs/es/instalacion.html](../../../docs/es/instalacion.html) — enlaces de navegación y tarjeta; sin operaciones públicas.
- [docs/assets/site.css](../../../docs/assets/site.css) — navegación y tarjeta adaptable; regla móvil hasta 980 px; sin operaciones públicas.
- [docs/assets/language-switcher.js](../../../docs/assets/language-switcher.js) — cambio de idioma y conservación del fragmento; no exporta operaciones públicas.

**Diagramas:**

- Componentes: [PlantUML](artifacts/T-002-components.puml) y [SVG](artifacts/T-002-components.svg).
- Secuencia: [PlantUML](artifacts/T-002-sequence.puml) y [SVG](artifacts/T-002-sequence.svg).

<a id="t-003"></a>
## T-003 — Validar contenido, navegación y presentación

**Casos de uso:** [UC-001](instalacion-y-primeros-pasos.plan.md#uc-001), [UC-002](instalacion-y-primeros-pasos.plan.md#uc-002), [UC-003](instalacion-y-primeros-pasos.plan.md#uc-003), [UC-004](instalacion-y-primeros-pasos.plan.md#uc-004).

- [x] Contrastar los procedimientos y avisos con las fuentes locales de Sencif; comprobar equivalencia, enlaces, idioma, navegación, teclado, recursos y adaptación en las diez páginas.
- [x] Ejecutar las comprobaciones de navegador disponibles, registrar las limitaciones y generar y verificar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos:**

- Páginas inglesas revisadas: [docs/index.html](../../../docs/index.html), [docs/how-it-works.html](../../../docs/how-it-works.html), [docs/structure.html](../../../docs/structure.html), [docs/skills.html](../../../docs/skills.html) y [docs/installation.html](../../../docs/installation.html) — documentos estáticos, sin operaciones públicas.
- Páginas españolas revisadas: [docs/es/index.html](../../../docs/es/index.html), [docs/es/como-funciona.html](../../../docs/es/como-funciona.html), [docs/es/estructura.html](../../../docs/es/estructura.html), [docs/es/skills.html](../../../docs/es/skills.html) y [docs/es/instalacion.html](../../../docs/es/instalacion.html) — documentos estáticos, sin operaciones públicas.
- [docs/assets/site.css](../../../docs/assets/site.css) — estilos y comportamiento responsive comprobados; sin operaciones públicas.
- [docs/assets/language-switcher.js](../../../docs/assets/language-switcher.js) — cambio bidireccional de idioma y fragmentos comprobado; no exporta operaciones públicas.

**Diagramas:**

- Componentes: [PlantUML](artifacts/T-003-components.puml) y [SVG](artifacts/T-003-components.svg).
- Secuencia: [PlantUML](artifacts/T-003-sequence.puml) y [SVG](artifacts/T-003-sequence.svg).

<a id="t-004"></a>
## T-004 — Confirmar el acceso público antes de publicar el sitio

**Casos de uso:** [UC-003](instalacion-y-primeros-pasos.plan.md#uc-003).

- [ ] Verificar en GitHub que el repositorio, la release y sus paquetes y los cuatro registros del ejemplo son accesibles públicamente; actualizar solo los estados respaldados por esa comprobación.

**Estado pendiente:** esta comprobación es una puerta previa a la publicación. La definición global indica que el repositorio continúa privado y que la release se publicará después de completar Sencif Web. La accesibilidad pública no se pudo confirmar en esta ejecución; volver a comprobarla antes de publicar y dejar el contenido y los enlaces sujetos a esa evidencia.