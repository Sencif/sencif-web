# Plan de trabajo: Ejemplos prácticos de Sencif

## Referencias y alcance

- Intención: [Ejemplos prácticos de Sencif](../../intention-catalog/ejemplos-practicos-sencif/ejemplos-practicos-sencif.md).
- Definición global: [REQ-006](../../project-definition.md#req-006) y equivalencia bilingüe [REQ-007](../../project-definition.md#req-007).
- Fecha de planificación: 1 de diciembre de 2026.

Esta iteración añadirá una guía práctica en inglés y español. Presentará una traza real seleccionada de la iteración 1 de Sencif Web, desde la intención y el requisito hasta los casos de uso, tareas, validación, código y diagramas; también incluirá un ejemplo adicional expresamente ilustrativo. La guía diferenciará registros reales, explicaciones editoriales y resultados comprobados. Los enlaces a los registros de GitHub se mostrarán con su estado de acceso, sin afirmar que sean públicos hasta verificarlos. No publicará automáticamente el contenido de `.agents/` ni duplicará las guías del ciclo, la estructura, las skills o la instalación.

## Reutilización y punto de partida

El [mapa acumulado](../code-map.md) documenta las páginas y estilos que pueden reutilizarse. `docs/structure.html` ya explica la jerarquía REQ → UC → T → código y contiene una traza seleccionada de la iteración 2; `docs/installation.html` enlaza registros seleccionados de la iteración 1 y explica su estado de acceso. La iteración creará una página dedicada para los ejemplos, tomará esas páginas como referencia editorial, reutilizará `docs/assets/site.css`, el selector de idioma y el marcado de navegación, y activará el acceso desde las páginas existentes. No se añadirán dependencias de ejecución.

## Casos de uso

<a id="uc-001"></a>
### UC-001 — Seguir una traza real de Sencif Web

**Actor:** desarrollador o equipo de ingeniería.

**Requisitos:** [REQ-006](../../project-definition.md#req-006), [REQ-007](../../project-definition.md#req-007) y [REQ-001](../../project-definition.md#req-001).

La persona recorre una traza documentada desde [REQ-001](../../project-definition.md#req-001) y la intención de portada bilingüe hasta los casos de uso, las tareas de la iteración 1, su informe de validación y el código seleccionado. Distingue el resumen de los enlaces a los registros originales y consulta el estado de disponibilidad pública.

<a id="uc-002"></a>
### UC-002 — Interpretar un ejemplo ilustrativo

**Actor:** desarrollador o equipo de ingeniería.

**Requisitos:** [REQ-006](../../project-definition.md#req-006) y [REQ-007](../../project-definition.md#req-007).

La persona lee en inglés o español un ejemplo didáctico de una intención pequeña y reconoce cómo podría expresarse mediante plan, tareas, comprobaciones y código, sin confundirlo con una funcionalidad o resultado implementado en Sencif Web.

<a id="uc-003"></a>
### UC-003 — Consultar los ejemplos en ambos idiomas

**Actor:** persona visitante.

**Requisitos:** [REQ-006](../../project-definition.md#req-006) y [REQ-007](../../project-definition.md#req-007).

La persona accede a la guía desde la navegación del sitio, identifica el idioma activo y puede cambiar a la página equivalente conservando, cuando exista, la sección consultada.

## Tareas

### T-001 — Crear la guía bilingüe y sus ejemplos

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002).

Crear las páginas de ejemplos en `docs/examples.html` y `docs/es/ejemplos.html`. Presentar la relación entre requisito, caso de uso, tarea y código con extractos seleccionados de la iteración 1 y con un ejemplo ilustrativo claramente rotulado. Enlazar la intención, el plan, las tareas, la validación, el mapa y el código; señalar que el acceso externo a los registros no está confirmado. Mantener el contenido exacto dentro de lo que documentan las fuentes locales.

### T-002 — Integrar la guía en la navegación y las páginas de entrada

**Casos de uso:** [UC-003](#uc-003).

Añadir el enlace a ejemplos en las navegaciones de escritorio y móvil en ambos idiomas y activar las tarjetas de ejemplos de las dos portadas. Mantener rutas, etiquetas, `lang`, `hreflang`, selector de idioma y fragmentos equivalentes.

### T-003 — Validar contenido, trazabilidad y experiencia bilingüe

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002), [UC-003](#uc-003).

Contrastar la traza con los registros locales de la iteración 1 y el código; comprobar enlaces y anclas internas, equivalencia semántica, metadatos, navegación, teclado y presentación adaptable. Ejecutar la validación disponible en navegador y regresión de las páginas de entrada y guías afectadas. Generar y comprobar los diagramas de las tareas completadas.

### T-004 — Confirmar la disponibilidad pública de los registros enlazados

**Casos de uso:** [UC-001](#uc-001).

Comprobar el acceso público directo a la página del repositorio Sencif Web y a la intención, plan, tareas, informe de validación, mapa y archivos fuente seleccionados. Registrar los destinos inaccesibles o no verificables. Marcar esta tarea como completada únicamente cuando los artefactos requeridos sean accesibles públicamente; no modificar permisos ni publicar contenido como parte de esta iteración.

## Criterios de éxito y comprobaciones previstas

1. Las páginas bilingües permiten recorrer el vínculo entre intención, plan, tareas, validación y código. Se contrastarán los extractos con los archivos locales de la iteración 1 y se seguirán sus vínculos.
2. La guía ofrece al menos una traza real de Sencif Web y enlaces a los artefactos públicos seleccionados. El acceso a los enlaces se probará directamente; si no se puede confirmar, este criterio y T-004 quedarán pendientes.
3. La guía distingue registros reales, contenido ilustrativo y resultados comprobados. Se contrastarán estados y afirmaciones con las fuentes, y se revisarán explícitamente las etiquetas editoriales.
4. Inglés y español son semánticamente equivalentes, están enlazados y son accesibles desde la navegación. Se comprobarán `lang`, `hreflang`, selector, rutas, anclas y acceso desde escritorio y móvil.
5. El ejemplo adicional está identificado como ilustrativo y no se atribuye al trabajo implementado. Se revisarán los textos y los rótulos en ambas versiones.

## AI Agent Participation

| Agent | Provider | Model | Activities | Date |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 | Revisión de configuración, requisitos, intención, mapa acumulado y fuentes existentes; preparación del plan | 2026-12-01 |
