# Tareas: Estructura documental de Sencif

Las tareas siguen el [plan de trabajo](estructura-documental-sencif.plan.md). Se marcarán como completadas al terminar la implementación correspondiente y generar y verificar sus diagramas PlantUML y SVG.

<a id="t-001"></a>
## T-001 — Crear la guía documental bilingüe y sus ejemplos seleccionados

**Casos de uso:** [UC-001](estructura-documental-sencif.plan.md#uc-001), [UC-002](estructura-documental-sencif.plan.md#uc-002).

- [x] Crear las dos páginas con la estructura documental, sus relaciones y los ejemplos ilustrativos y reales seleccionados, con la base documental y el estado de acceso claramente identificados.
- [x] Documentar los elementos implementados y generar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos**

- [docs/structure.html](../../../docs/structure.html): guía inglesa con `lang=en`, metadatos, relaciones documentales, trazabilidad y extractos seleccionados. Operaciones públicas: ninguna.
- [docs/es/estructura.html](../../../docs/es/estructura.html): guía española equivalente con `lang=es`, metadatos, anclas y extractos seleccionados. Operaciones públicas: ninguna.
- [docs/assets/site.css](../../../docs/assets/site.css): presentación compartida de tarjetas documentales, árbol de trazabilidad, extractos y registros. Operaciones públicas: ninguna.
- [docs/assets/language-switcher.js](../../../docs/assets/language-switcher.js): IIFE con listener interno `click` en `data-language-link` que conserva el fragmento. No exporta operaciones públicas.
- [docs/assets/sencif-logo-dark.svg](../../../docs/assets/sencif-logo-dark.svg) y [docs/assets/favicon.ico](../../../docs/assets/favicon.ico): recursos de marca cargados por ambas guías.

**Diagramas**

- Componentes: [fuente PlantUML](artifacts/T-001-components.puml) · [SVG](artifacts/T-001-components.svg).
- Secuencia: [fuente PlantUML](artifacts/T-001-sequence.puml) · [SVG](artifacts/T-001-sequence.svg).

<a id="t-002"></a>
## T-002 — Integrar la navegación y la presentación adaptable

**Casos de uso:** [UC-001](estructura-documental-sencif.plan.md#uc-001), [UC-003](estructura-documental-sencif.plan.md#uc-003).

- [x] Integrar la guía en la navegación de escritorio y móvil y en las portadas y guías existentes; completar los enlaces y metadatos entre idiomas.
- [x] Presentar de forma adaptable y accesible los diagramas, ejemplos y referencias con los estilos compartidos existentes.
- [x] Documentar los elementos implementados y generar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos**

- [docs/index.html](../../../docs/index.html) y [docs/es/index.html](../../../docs/es/index.html): enlaces a la guía en navegación de escritorio y móvil y en las tarjetas de contenido. Operaciones públicas: ninguna.
- [docs/how-it-works.html](../../../docs/how-it-works.html) y [docs/es/como-funciona.html](../../../docs/es/como-funciona.html): enlaces a la estructura en navegación de escritorio y móvil. Operaciones públicas: ninguna.
- [docs/structure.html](../../../docs/structure.html) y [docs/es/estructura.html](../../../docs/es/estructura.html): enlaces de navegación, idioma activo y rutas alternas con anclas equivalentes. Operaciones públicas: ninguna.
- [docs/assets/site.css](../../../docs/assets/site.css): navegación y enlaces de contenido existentes más estilos adaptables de la guía documental. Operaciones públicas: ninguna.
- [docs/assets/language-switcher.js](../../../docs/assets/language-switcher.js): listener interno `click` que conserva el fragmento al cambiar de idioma. No exporta operaciones públicas.
- [docs/assets/sencif-logo-dark.svg](../../../docs/assets/sencif-logo-dark.svg) y [docs/assets/favicon.ico](../../../docs/assets/favicon.ico): recursos de marca compartidos por las seis páginas.

**Diagramas**

- Componentes: [fuente PlantUML](artifacts/T-002-components.puml) · [SVG](artifacts/T-002-components.svg).
- Secuencia: [fuente PlantUML](artifacts/T-002-sequence.puml) · [SVG](artifacts/T-002-sequence.svg).

<a id="t-003"></a>
## T-003 — Validar exactitud, enlaces y regresión bilingüe

**Casos de uso:** [UC-001](estructura-documental-sencif.plan.md#uc-001), [UC-002](estructura-documental-sencif.plan.md#uc-002), [UC-003](estructura-documental-sencif.plan.md#uc-003).

- [x] Verificar exactitud documental, enlaces y anclas, selección de ejemplos, equivalencia semántica, navegación, metadatos, recursos, teclado y diseño adaptable en las páginas afectadas.
- [x] Registrar criterios, resultados, límites del entorno y comprobaciones no ejecutadas; generar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos**

- [docs/index.html](../../../docs/index.html) y [docs/es/index.html](../../../docs/es/index.html): rutas, navegación, idioma, metadatos y portadas comprobados. Operaciones públicas: ninguna.
- [docs/how-it-works.html](../../../docs/how-it-works.html) y [docs/es/como-funciona.html](../../../docs/es/como-funciona.html): rutas, navegación, idioma, metadatos y guías de trabajo comprobados. Operaciones públicas: ninguna.
- [docs/structure.html](../../../docs/structure.html) y [docs/es/estructura.html](../../../docs/es/estructura.html): enlaces internos, anclas, metadatos, extractos y equivalencia bilingüe comprobados. Operaciones públicas: ninguna.
- [docs/assets/site.css](../../../docs/assets/site.css): distribución, foco y anchuras adaptables comprobados. Operaciones públicas: ninguna.
- [docs/assets/language-switcher.js](../../../docs/assets/language-switcher.js): listener interno `click` que conserva `window.location.hash`; no exporta operaciones públicas.
- [docs/assets/sencif-logo-dark.svg](../../../docs/assets/sencif-logo-dark.svg) y [docs/assets/favicon.ico](../../../docs/assets/favicon.ico): carga local comprobada en las seis rutas.
- [browser-validation.json](artifacts/browser-validation.json): rutas, recursos, anclas, cambios de idioma, anchuras, errores y límites registrados.
- [estructura-documental-sencif.validation.md](estructura-documental-sencif.validation.md): resultados relacionados con los criterios del plan.

**Informe y evidencia visual**

- [Captura de escritorio en inglés](artifacts/structure-desktop-en.png) · [captura móvil en español](artifacts/structure-mobile-es.png).

**Diagramas**

- Componentes: [fuente PlantUML](artifacts/T-003-components.puml) · [SVG](artifacts/T-003-components.svg).
- Secuencia: [fuente PlantUML](artifacts/T-003-sequence.puml) · [SVG](artifacts/T-003-sequence.svg).
