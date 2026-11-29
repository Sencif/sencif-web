# Plan de trabajo: Estructura documental de Sencif

## Referencias y alcance

- Intención: [Estructura documental de Sencif](../../intention-catalog/estructura-documental-sencif/estructura-documental-sencif.md).
- Definición global: [REQ-004](../../project-definition.md#req-004).
- Procedimiento operativo: [index.md](../../index.md).
- Base documental consultada: árbol de trabajo de Sencif Web basado en la revisión `2260dfa`, incluido el contenido de la iteración 2 disponible localmente, el 29 de noviembre de 2026. El hash no identifica los archivos de la iteración 2 que aún no están registrados en Git y no es una release de Sencif.

Esta iteración incorporará una guía estática bilingüe en `docs/structure.html` y `docs/es/estructura.html`. Explicará cómo se relacionan `AGENTS.md`, `.agents/index.md`, `project-definition.md`, el catálogo de intenciones, la configuración y los documentos de una iteración, los artefactos de tarea y el mapa acumulado. Diferenciará la orientación transversal de la definición del proyecto de las instrucciones operativas del agente.

La guía presentará un ejemplo real seleccionado de la iteración 2 de este sitio: REQ-002 → UC-001 → T-001 → páginas `how-it-works.html` y `es/como-funciona.html`. Como los registros de esa iteración no están en el commit `2260dfa` y el repositorio está privado, la guía publicará extractos seleccionados con anclas navegables, identificará sus rutas originales y describirá el contenido de sus diagramas. Las explicaciones generales se distinguirán de los registros reales. No se publicará automáticamente `.agents/` ni se ofrecerán permalinks que no resuelven.

## Reutilización y punto de partida

El [mapa acumulado](../code-map.md) no contiene aún REQ-004 ni código asociado que reutilizar. Las páginas y hojas de estilo relevantes se contrastaron con el código existente. La implementación reutilizará la cabecera, el pie, la navegación adaptable, `docs/assets/site.css`, `docs/assets/language-switcher.js`, el logotipo y el favicon utilizados por la guía anterior. Las páginas seguirán siendo HTML independiente por idioma, con CSS nativo y sin nuevas dependencias de ejecución.

## Casos de uso

<a id="uc-001"></a>
### UC-001 — Comprender la función de cada documento

**Actor:** persona visitante.

La persona entiende cómo `AGENTS.md` conduce a las instrucciones operativas de `.agents/index.md`, cómo `project-definition.md` orienta el trabajo transversalmente y cómo se organizan las intenciones, la configuración y los registros de iteración.

**Requisito:** [REQ-004](../../project-definition.md#req-004).

<a id="uc-002"></a>
### UC-002 — Seguir una traza desde el requisito hasta el código

**Actor:** persona visitante.

La persona puede seguir los enlaces de un ejemplo seleccionado desde un requisito a un caso de uso, una tarea, su validación, sus diagramas y el código asociado. Distingue los registros reales de las explicaciones ilustrativas y reconoce cuándo el acceso al repositorio está restringido.

**Requisito:** [REQ-004](../../project-definition.md#req-004).

<a id="uc-003"></a>
### UC-003 — Consultar la guía en el idioma elegido

**Actor:** persona visitante.

La persona abre la guía desde la navegación del sitio y puede pasar a la página equivalente en el otro idioma conservando, cuando exista, la sección consultada.

**Requisito:** [REQ-004](../../project-definition.md#req-004).

## Tareas propuestas

### T-001 — Crear la guía documental bilingüe y sus ejemplos seleccionados

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002).

Crear las dos páginas con la función de los documentos del framework, sus relaciones y la jerarquía requisito → caso de uso → tarea → código. Explicar el propósito de planes, tareas, validaciones, diagramas y mapa acumulado sin repetir sus normas completas. Añadir el ejemplo real seleccionado de la iteración 2 como extractos públicos con anclas navegables, indicar las rutas de los registros fuente y explicar que los originales del repositorio privado requieren acceso. Distinguir el registro real de las explicaciones generales. Identificar la base documental y su fecha.

### T-002 — Integrar la navegación y la presentación adaptable

**Casos de uso:** [UC-001](#uc-001), [UC-003](#uc-003).

Enlazar la guía desde las navegaciones de escritorio y móvil y desde las tarjetas de contenido de las dos portadas y de las guías existentes. Añadir navegación y alternates de idioma en las páginas nuevas, reutilizar el selector existente y ampliar los estilos compartidos para diagramas de trazabilidad, ejemplos y referencias documentales. Mantener foco visible, contraste y ausencia de desbordamiento horizontal en inglés y español.

### T-003 — Validar exactitud, enlaces y regresión bilingüe

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002), [UC-003](#uc-003).

Contrastar los contenidos con REQ-004, `.agents/index.md`, la definición del proyecto, las plantillas, las skills pertinentes y los registros seleccionados de la iteración 2. Comprobar los permalinks, las anclas, los ejemplos, la equivalencia semántica, la navegación en ambos idiomas, los recursos, el foco y las anchuras móviles y de escritorio. Verificar el entorno antes de utilizar Playwright CLI y registrar los límites de navegadores y las comprobaciones no ejecutadas.

## Criterios de éxito y comprobaciones previstas

1. La guía distingue correctamente el punto de entrada operativo, las instrucciones del agente, la orientación transversal del proyecto, las intenciones y los documentos de iteración. Se contrastará con `AGENTS.md`, `.agents/index.md` y la definición global.
2. El contenido explica cómo se relacionan `*.plan.md`, `*.tasks.md`, `*.validation.md`, los diagramas por tarea y `code-map.md`, sin sustituir las normas completas. Se revisarán los documentos seleccionados y la descripción publicada.
3. La jerarquía REQ → UC → Tarea → código queda representada con enlaces directos a los extractos seleccionados, anclas estables y páginas de código existentes. Se comprobarán los destinos y la indicación de que los documentos fuente originales requieren acceso.
4. El ejemplo real se identifica como registro de la iteración 2 de Sencif Web y no como ejemplo de una release de Sencif. Los ejemplos ilustrativos se distinguen expresamente. Se contrastarán las páginas, tareas, validación, mapa y diagramas de referencia.
5. La guía existe en inglés y español, con contenido equivalente, enlaces de idioma y acceso desde la navegación de escritorio y móvil del sitio. Se recorrerán las páginas en ambos idiomas y el cambio de idioma con fragmento.
6. Las páginas declaran idioma y metadatos descriptivos correctos, y cargan sin enlaces locales rotos, errores de consola ni desbordamiento horizontal en los tamaños pertinentes. Playwright CLI comprobará las rutas HTTP locales; se registrarán límites del navegador.
