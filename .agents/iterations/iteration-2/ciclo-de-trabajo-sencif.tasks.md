# Tareas: Ciclo de trabajo de Sencif

Las tareas siguen el [plan de trabajo](ciclo-de-trabajo-sencif.plan.md). Cada estado se marcará al completar la implementación correspondiente, los diagramas exigidos y sus SVG.

<a id="t-001"></a>
## T-001 — Crear la guía bilingüe del flujo de trabajo

**Casos de uso:** [UC-001](ciclo-de-trabajo-sencif.plan.md#uc-001), [UC-002](ciclo-de-trabajo-sencif.plan.md#uc-002).

- [x] Crear las páginas inglesa y española con el ciclo completo, la distinción entre orientación transversal e instrucciones operativas, las dos rutas de planificación, la participación humana y del agente, la reutilización del mapa, ejemplos ilustrativos y la referencia documental consultada.
- [x] Documentar los elementos implementados y generar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos**

- [docs/how-it-works.html](../../../docs/how-it-works.html): guía inglesa con las etapas, las dos rutas del plan, ejemplos de configuración, responsabilidades, referencia documental y metadatos `lang=en`, `canonical` y `hreflang`. Operaciones públicas: ninguna.
- [docs/es/como-funciona.html](../../../docs/es/como-funciona.html): guía española equivalente, con `lang=es`, rutas alternas y anclas equivalentes. Operaciones públicas: ninguna.
- [docs/assets/site.css](../../../docs/assets/site.css): estilos compartidos de la guía, su diagrama de etapas, modos, ejemplos y distribución responsiva. Operaciones públicas: ninguna.
- [docs/assets/language-switcher.js](../../../docs/assets/language-switcher.js): listener interno `click` para `data-language-link`, conserva el fragmento al cambiar de idioma. No exporta operaciones públicas.
- [docs/assets/sencif-logo-dark.svg](../../../docs/assets/sencif-logo-dark.svg) y [docs/assets/favicon.ico](../../../docs/assets/favicon.ico): recursos de marca cargados por ambas guías.

**Diagramas**

- Componentes: [fuente PlantUML](artifacts/T-001-components.puml) · [SVG](artifacts/T-001-components.svg).
- Secuencia: [fuente PlantUML](artifacts/T-001-sequence.puml) · [SVG](artifacts/T-001-sequence.svg).

<a id="t-002"></a>
## T-002 — Integrar la navegación y la presentación de la guía

**Casos de uso:** [UC-002](ciclo-de-trabajo-sencif.plan.md#uc-002), [UC-003](ciclo-de-trabajo-sencif.plan.md#uc-003).

- [x] Enlazar la guía desde ambas portadas, completar la navegación de las páginas nuevas y conservar los enlaces de idioma y sus fragmentos.
- [x] Implementar la presentación responsiva y accesible de las etapas, diagramas, ejemplos y responsabilidades mediante los estilos compartidos existentes.
- [x] Documentar los elementos implementados y generar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos**

- [docs/index.html](../../../docs/index.html) y [docs/es/index.html](../../../docs/es/index.html): enlaces a la guía en navegación de escritorio y móvil y en la tarjeta de contenidos; etiquetas de disponibilidad actualizadas. Operaciones públicas: ninguna.
- [docs/how-it-works.html](../../../docs/how-it-works.html) y [docs/es/como-funciona.html](../../../docs/es/como-funciona.html): navegación completa, idioma activo y enlaces alternos con anclas equivalentes. Operaciones públicas: ninguna.
- [docs/assets/site.css](../../../docs/assets/site.css): estado de página actual, foco en el encabezado, enlaces de la tarjeta y diagramas responsivos. Operaciones públicas: ninguna.
- [docs/assets/language-switcher.js](../../../docs/assets/language-switcher.js): listener interno `click` para `data-language-link`, conserva el fragmento al cambiar de idioma. No exporta operaciones públicas.
- [docs/assets/sencif-logo-dark.svg](../../../docs/assets/sencif-logo-dark.svg) y [docs/assets/favicon.ico](../../../docs/assets/favicon.ico): recursos compartidos del encabezado de portada y guías.

**Diagramas**

- Componentes: [fuente PlantUML](artifacts/T-002-components.puml) · [SVG](artifacts/T-002-components.svg).
- Secuencia: [fuente PlantUML](artifacts/T-002-sequence.puml) · [SVG](artifacts/T-002-sequence.svg).

<a id="t-003"></a>
## T-003 — Validar la guía, los modos y la regresión bilingüe

**Casos de uso:** [UC-001](ciclo-de-trabajo-sencif.plan.md#uc-001), [UC-002](ciclo-de-trabajo-sencif.plan.md#uc-002), [UC-003](ciclo-de-trabajo-sencif.plan.md#uc-003).

- [x] Verificar el contenido y los modos con los documentos de referencia; comprobar equivalencia semántica, navegación, metadatos, cambio de idioma con fragmento, recursos, accesibilidad básica y diseño adaptable de la guía y las portadas existentes.
- [x] Registrar los criterios, los resultados, los límites del entorno y las comprobaciones no ejecutadas; generar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos**

- [docs/index.html](../../../docs/index.html) y [docs/es/index.html](../../../docs/es/index.html): navegación, acceso a la guía, metadatos y contenido de portada comprobados. Operaciones públicas: ninguna.
- [docs/how-it-works.html](../../../docs/how-it-works.html) y [docs/es/como-funciona.html](../../../docs/es/como-funciona.html): flujo, modos, ejemplos, navegación y metadatos comprobados. Operaciones públicas: ninguna.
- [docs/assets/site.css](../../../docs/assets/site.css): adaptación de la portada y la guía comprobada en diez anchuras por página. Operaciones públicas: ninguna.
- [docs/assets/language-switcher.js](../../../docs/assets/language-switcher.js): listener interno `click` de cambio de idioma y conservación de fragmento comprobados. No exporta operaciones públicas.
- [docs/assets/sencif-logo-dark.svg](../../../docs/assets/sencif-logo-dark.svg) y [docs/assets/favicon.ico](../../../docs/assets/favicon.ico): carga HTTP local comprobada.

**Informe y evidencias**

- [Informe de validación](ciclo-de-trabajo-sencif.validation.md).
- [Resultados estructurados de navegador](artifacts/browser-validation.json).
- [Captura de escritorio en inglés](artifacts/guide-desktop-en.png) · [captura móvil en español](artifacts/guide-mobile-es.png).

**Diagramas**

- Componentes: [fuente PlantUML](artifacts/T-003-components.puml) · [SVG](artifacts/T-003-components.svg).
- Secuencia: [fuente PlantUML](artifacts/T-003-sequence.puml) · [SVG](artifacts/T-003-sequence.svg).
