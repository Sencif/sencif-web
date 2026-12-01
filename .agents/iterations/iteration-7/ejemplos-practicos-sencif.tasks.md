# Tareas: Ejemplos prácticos de Sencif

Las tareas siguen el [plan de trabajo](ejemplos-practicos-sencif.plan.md) y cubren [REQ-006](../../project-definition.md#req-006), con equivalencia bilingüe conforme a [REQ-007](../../project-definition.md#req-007).

<a id="t-001"></a>
## T-001 — Crear la guía bilingüe y sus ejemplos

**Casos de uso:** [UC-001](ejemplos-practicos-sencif.plan.md#uc-001), [UC-002](ejemplos-practicos-sencif.plan.md#uc-002).

- [x] Crear las dos páginas con la traza real de la iteración 1, enlaces seleccionados y un ejemplo ilustrativo claramente identificado.
- [x] Documentar componentes y generar y comprobar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos**

- [docs/examples.html](../../../docs/examples.html): guía inglesa estática con la traza real, los enlaces públicos a registros y código, y el ejemplo ilustrativo; sin operaciones públicas.
- [docs/es/ejemplos.html](../../../docs/es/ejemplos.html): guía española equivalente con vistas previas de las portadas inglesa y española; sin operaciones públicas.
- [docs/assets/site.css](../../../docs/assets/site.css): estilos de `.guide-hero`, `.guide-section`, `.trace-example`, `.trace-tree` y `.example-context-grid`; sin operaciones públicas.
- [docs/assets/language-switcher.js](../../../docs/assets/language-switcher.js): listener interno de clic en `data-language-link`, conserva el fragmento actual; no exporta operaciones públicas.
- [docs/assets/sencif-logo-dark.svg](../../../docs/assets/sencif-logo-dark.svg) y [docs/assets/favicon.ico](../../../docs/assets/favicon.ico): recursos de marca referenciados por ambas páginas.

**Diagramas**

- Componentes: [PlantUML](artifacts/T-001-components.puml) y [SVG](artifacts/T-001-components.svg).
- Secuencia: [PlantUML](artifacts/T-001-sequence.puml) y [SVG](artifacts/T-001-sequence.svg).

<a id="t-002"></a>
## T-002 — Integrar la guía en la navegación y las páginas de entrada

**Casos de uso:** [UC-003](ejemplos-practicos-sencif.plan.md#uc-003).

- [x] Activar ejemplos en los menús de escritorio y móvil y en las tarjetas de ambas portadas; conservar el cambio de idioma y las secciones.
- [x] Documentar componentes y generar y comprobar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos**

- Páginas inglesas: [docs/index.html](../../../docs/index.html), [docs/how-it-works.html](../../../docs/how-it-works.html), [docs/structure.html](../../../docs/structure.html), [docs/skills.html](../../../docs/skills.html), [docs/installation.html](../../../docs/installation.html) y [docs/examples.html](../../../docs/examples.html): enlace Examples en menú y destino equivalente; portada con tarjeta activa; sin operaciones públicas.
- Páginas españolas: [docs/es/index.html](../../../docs/es/index.html), [docs/es/como-funciona.html](../../../docs/es/como-funciona.html), [docs/es/estructura.html](../../../docs/es/estructura.html), [docs/es/skills.html](../../../docs/es/skills.html), [docs/es/instalacion.html](../../../docs/es/instalacion.html) y [docs/es/ejemplos.html](../../../docs/es/ejemplos.html): enlace Ejemplos en menú y destino equivalente; portada con tarjeta activa; sin operaciones públicas.
- [docs/assets/language-switcher.js](../../../docs/assets/language-switcher.js): listener de clic vinculado a `data-language-link`; conserva `window.location.hash`; sin operaciones exportadas.

**Diagramas**

- Componentes: [PlantUML](artifacts/T-002-components.puml) y [SVG](artifacts/T-002-components.svg).
- Secuencia: [PlantUML](artifacts/T-002-sequence.puml) y [SVG](artifacts/T-002-sequence.svg).

<a id="t-003"></a>
## T-003 — Validar contenido, trazabilidad y experiencia bilingüe

**Casos de uso:** [UC-001](ejemplos-practicos-sencif.plan.md#uc-001), [UC-002](ejemplos-practicos-sencif.plan.md#uc-002), [UC-003](ejemplos-practicos-sencif.plan.md#uc-003).

- [x] Contrastar la traza con registros locales; comprobar enlaces y anclas internos, equivalencia, navegación móvil, selector y fragmentos; probar anchuras y consola en Edge.
- [x] Registrar resultados y límites, y generar y comprobar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos verificados**

- [docs/examples.html](../../../docs/examples.html) y [docs/es/ejemplos.html](../../../docs/es/ejemplos.html): idiomas, metadatos alternos, secciones, enlaces internos y rótulos real/ilustrativo revisados; sin operaciones públicas.
- [docs/index.html](../../../docs/index.html), [docs/es/index.html](../../../docs/es/index.html), las ocho guías existentes enlazadas arriba y [docs/assets/site.css](../../../docs/assets/site.css): integración local y ausencia de desbordamiento en anchuras probadas; sin operaciones públicas.
- [docs/assets/language-switcher.js](../../../docs/assets/language-switcher.js): cambio entre equivalentes y conservación de `#illustrative` comprobados; listener interno, sin operaciones exportadas.

**Informe:** [resultado y límites](ejemplos-practicos-sencif.validation.md).

**Diagramas**

- Componentes: [PlantUML](artifacts/T-003-components.puml) y [SVG](artifacts/T-003-components.svg).
- Secuencia: [PlantUML](artifacts/T-003-sequence.puml) y [SVG](artifacts/T-003-sequence.svg).

<a id="t-004"></a>
## T-004 — Confirmar la disponibilidad pública de los registros enlazados

**Casos de uso:** [UC-001](ejemplos-practicos-sencif.plan.md#uc-001).

- [x] Confirmar el acceso al repositorio y a los registros enlazados mediante solicitudes HTTPS sin credenciales y verificar las anclas de la traza.
- [x] Generar los diagramas de componentes y secuencia y comprobar sus SVG y enlaces relativos.

**Resultado (2026-12-01).** Las doce rutas distintas de la traza respondieron HTTP 200. Los Markdown públicos contienen las anclas de requisito, caso de uso y tarea. El [informe de validación](ejemplos-practicos-sencif.validation.md) conserva el resultado anterior de 404 y la comprobación posterior.

**Componentes y elementos**

- [docs/examples.html](../../../docs/examples.html) y [docs/es/ejemplos.html](../../../docs/es/ejemplos.html) contienen los mismos destinos públicos para el repositorio, los registros y los archivos fuente. Son páginas estáticas sin operaciones públicas.

**Diagramas**

- Componentes. [PlantUML](artifacts/T-004-components.puml) y [SVG](artifacts/T-004-components.svg).
- Secuencia. [PlantUML](artifacts/T-004-sequence.puml) y [SVG](artifacts/T-004-sequence.svg).
