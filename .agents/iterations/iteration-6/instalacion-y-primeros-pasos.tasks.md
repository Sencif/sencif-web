# Tareas: Instalación y primeros pasos con Sencif

Las tareas siguen el [plan de trabajo](instalacion-y-primeros-pasos.plan.md) y el alcance de [REQ-003](../../project-definition.md#req-003), con equivalencia bilingüe conforme a [REQ-007](../../project-definition.md#req-007). Una tarea se marcará como completada al terminar su implementación y generar y verificar sus diagramas PlantUML y SVG.

<a id="t-001"></a>
## T-001 — Crear la guía bilingüe de instalación y primeros pasos

**Casos de uso:** [UC-001](instalacion-y-primeros-pasos.plan.md#uc-001), [UC-002](instalacion-y-primeros-pasos.plan.md#uc-002), [UC-003](instalacion-y-primeros-pasos.plan.md#uc-003), [UC-004](instalacion-y-primeros-pasos.plan.md#uc-004).

- [x] Crear ambas páginas con pasos de incorporación, prerrequisitos, herramientas opcionales, licencia, marca, adaptación de ejemplos y configuración de la primera iteración, contrastados con las fuentes disponibles; enlazar la release v1.0.0, el historial y sus archivos fuente.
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

- [x] Confirmar que `Sencif/Sencif` es público y actualizar en las páginas bilingües el estado del repositorio oficial.
- [x] Confirmar que la release `v1.0.0` está publicada y no tiene assets adicionales; enlazar su página, el historial y los archivos fuente ZIP/TAR.GZ mediante las URLs canónicas de la etiqueta especificadas en la documentación oficial de GitHub.
- [x] Confirmar la visibilidad pública del repositorio Sencif Web y recuperar los cuatro registros seleccionados mediante la integración de GitHub el 1 de diciembre de 2026.
- [x] Descargar los dos archivos fuente desde las URLs canónicas anunciadas, verificar su integridad y comprobar que su contenido coincide con la etiqueta `v1.0.0`.
- [x] Actualizar ambas guías con las descargas verificadas y generar y comprobar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos modificados:**

- Páginas inglesas: [docs/index.html](../../../docs/index.html), [docs/how-it-works.html](../../../docs/how-it-works.html), [docs/structure.html](../../../docs/structure.html), [docs/skills.html](../../../docs/skills.html) y [docs/installation.html](../../../docs/installation.html) — estado público del repositorio oficial en navegación y pie; la portada también lo indica en su mensaje de acceso. La guía de instalación incluye el estado de la release v1.0.0, sus enlaces de descarga de fuentes y la disponibilidad pública confirmada de los cuatro registros de la iteración 1. Páginas estáticas, sin operaciones públicas.
- Páginas españolas: [docs/es/index.html](../../../docs/es/index.html), [docs/es/como-funciona.html](../../../docs/es/como-funciona.html), [docs/es/estructura.html](../../../docs/es/estructura.html), [docs/es/skills.html](../../../docs/es/skills.html) y [docs/es/instalacion.html](../../../docs/es/instalacion.html) — estado público del repositorio oficial en navegación y pie; la portada también lo indica en su mensaje de acceso. La guía de instalación incluye el estado de la release v1.0.0, sus enlaces de descarga de fuentes y la disponibilidad pública confirmada de los cuatro registros de la iteración 1. Páginas estáticas, sin operaciones públicas.

**Diagramas**

- Componentes ([PlantUML](artifacts/T-004-components.puml), [SVG](artifacts/T-004-components.svg)).
- Secuencia ([PlantUML](artifacts/T-004-sequence.puml), [SVG](artifacts/T-004-sequence.svg)).

**Comprobación del 1 de diciembre de 2026.** Ambos repositorios, la release, el historial y los cuatro registros de Sencif Web devolvieron HTTP 200 sin autenticación. Los enlaces canónicos devolvieron un ZIP de 76 879 bytes y un TAR.GZ de 55 354 bytes tras la redirección a `codeload.github.com`. Los dos archivos contienen los mismos 40 archivos de la etiqueta `v1.0.0` del commit `0b55ed9d039d7f3e22cc40b056372d04f78b74f5`. El informe recoge la verificación y los intentos previos. [Informe de validación](instalacion-y-primeros-pasos.validation.md#descargas-verificadas).
