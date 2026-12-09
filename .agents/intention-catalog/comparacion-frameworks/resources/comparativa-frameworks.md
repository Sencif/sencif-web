# Comparativa de frameworks de desarrollo de software con agentes de IA

Documento de referencia para Sencif-web. Borrador de trabajo, no especificación normativa ni evaluación experimental.

Fecha de revisión preliminar: 9 de diciembre de 2026.

## Versiones de referencia

| Framework | Versión objetivo | Fecha de publicación o referencia | Fuente |
|---|---|---|---|
| Sencif | 1.0.0 | 30/11/2026 | [Release](https://github.com/Sencif/Sencif/releases/tag/v1.0.0) |
| GitHub Spec Kit | 1.4.9 | 08/12/2026 | [Release](https://github.com/github/spec-kit/releases/tag/v1.4.9) |
| OpenSpec | 2.3.0 | 02/12/2026 | [Release](https://github.com/Fission-AI/OpenSpec/releases/tag/v2.3.0) |
| BMAD Method | 7.2.1 | 07/12/2026 | [Release](https://github.com/bmad-code-org/BMAD-METHOD/releases/tag/v7.2.1) |
| Superpowers | 7.0.2 | 03/11/2026 | [Release](https://github.com/obra/superpowers/releases/tag/v7.0.2) |
| AI Unified Process | aiup-core 3.28.0 | Versión del manifiesto consultado | [Manifiesto](https://github.com/AI-Unified-Process/marketplace/blob/main/aiup-core/plugin.json) |
| Spec-Driven Template | f4434fc (commit) | 08/12/2026 | [Commit](https://github.com/asad-haider/spec-driven-template/commit/f4434fca9fa900a4c2e34d973f22b2066bcc47dc) |

AIUP distribuye plugins con versiones independientes; debe indicarse la versión de cada plugin si se evalúan capacidades ajenas al núcleo. Spec-Driven Template no tenía una release publicada en la consulta realizada; el commit no es una versión semántica. Las versiones de las releases anteriores fueron comprobadas, pero la revisión preliminar de capacidades consultó principalmente las ramas principales. Antes de publicar, fijar las fuentes en las etiquetas o commits exactos y revisar cada valoración. No dar por hecho que la rama principal coincide con la release.

## Leyenda y alcance

- ✓: capacidad contemplada explícitamente en la documentación consultada.
- ◐: capacidad parcial, opcional, dependiente de configuración o disponible mediante una extensión; indicar el alcance concreto.
- —: capacidad específica no identificada en la revisión preliminar. No equivale a afirmar que sea imposible o que no exista.
- ?: evidencia insuficiente o definición del criterio aún por precisar.

Las marcas describen capacidades documentadas, no tasas de éxito comprobadas. La tabla inicial es una hipótesis de comparación que debe verificarse celda a celda. No asignar puntuaciones globales ni inferir superioridad por el número de marcas. Usar criterios equivalentes para todos los proyectos. Separar requisitos normativos, capacidades opcionales, extensiones y resultados empíricos. Excluir funcionalidades de Sencif-dev que aún no estén publicadas en la versión evaluada.

## 1. Metodología

| Característica | Sencif 1.0.0 | Spec Kit 1.4.9 | OpenSpec 2.3.0 | BMAD 7.2.1 | Superpowers 7.0.2 | AIUP core 3.28.0 | Spec-Driven Template f4434fc |
|---|---|---|---|---|---|---|---|
| Enfoque principal | Intenciones | Especificaciones | Cambios | Historias y épicas | Skills y diseño | Requisitos y casos de uso | Especificaciones |
| Unidad de desarrollo | Iteración | Feature | Change | Story | Tarea / funcionalidad | Caso de uso | Slice |
| Desarrollo iterativo e incremental | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Independencia tecnológica | ✓ | ✓ | ✓ | ✓ | ✓ | ◐ Núcleo independiente; plugins por tecnología | ✓ |
| Compatibilidad con distintos agentes | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Roles de desarrollo predefinidos | — | ◐ | — | ✓ | ◐ | — | — |
| Fases tradicionales del Proceso Unificado | — | — | — | — | — | ✓ | — |

## 2. Requisitos y planificación

| Característica | Sencif 1.0.0 | Spec Kit 1.4.9 | OpenSpec 2.3.0 | BMAD 7.2.1 | Superpowers 7.0.2 | AIUP core 3.28.0 | Spec-Driven Template f4434fc |
|---|---|---|---|---|---|---|---|
| Definición global del proyecto | ✓ | ◐ Constitución | ✓ | ✓ | ◐ | ✓ | ✓ |
| Catálogo global de requisitos | ✓ | ◐ Por funcionalidad | ✓ | ✓ | ◐ | ✓ | ✓ |
| Casos de uso explícitos con identificadores | ✓ | — | — | — | — | ✓ | — |
| Catálogo de intenciones independiente | ✓ | — | — | — | — | — | — |
| Plan de trabajo persistente | ✓ | ✓ | ✓ Diseño | ✓ | ✓ | ◐ | ◐ |
| Documento independiente de tareas | ✓ | ✓ | ✓ | ◐ | ◐ | ◐ | ◐ |
| Aprobación humana previa | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Ejecución sin revisión manual del plan | ✓ | ◐ | ◐ | ✓ | ◐ | ✓ | ◐ |

## 3. Trazabilidad y documentación

| Característica | Sencif 1.0.0 | Spec Kit 1.4.9 | OpenSpec 2.3.0 | BMAD 7.2.1 | Superpowers 7.0.2 | AIUP core 3.28.0 | Spec-Driven Template f4434fc |
|---|---|---|---|---|---|---|---|
| Trazabilidad requisitos → implementación | ✓ | ✓ | ✓ | ✓ | ◐ | ✓ | ✓ |
| Trazabilidad requisitos → pruebas | ✓ | ✓ | ✓ | ◐ TEA | ◐ | ✓ | ✓ |
| Mapa de código acumulativo global | ✓ | — | — | — | — | — | — |
| Consulta específica de trazabilidad | ✓ | ◐ | ◐ | ◐ TEA | — | ✓ | ◐ |
| Historial documental de incrementos | ✓ | ✓ | ✓ | ✓ | ✓ | ◐ | ✓ |
| Informe de validación por incremento | ✓ | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ |
| Registro de participación de agentes y modelos | ✓ | — | — | — | — | — | — |
| Exportación de trazabilidad a CSV y PDF | ✓ | — | — | — | — | ◐ Informe HTML, no equivalencia de formatos | — |
| Registro formal de decisiones (ADR) | — | ◐ | ◐ | ◐ | — | ✓ | ✓ |

## 4. Modelado del software

| Característica | Sencif 1.0.0 | Spec Kit 1.4.9 | OpenSpec 2.3.0 | BMAD 7.2.1 | Superpowers 7.0.2 | AIUP core 3.28.0 | Spec-Driven Template f4434fc |
|---|---|---|---|---|---|---|---|
| Diagramas de casos de uso | ◐ | — | — | — | — | ✓ | — |
| Diagramas de componentes por tarea | ✓ | — | — | — | — | — | — |
| Diagramas de secuencia por tarea | ✓ | — | — | — | — | — | — |
| Generación sistemática de SVG mediante PlantUML | ✓ | — | — | — | — | — | — |
| Enlaces navegables desde UML al código | ✓ | — | — | — | — | — | — |
| Modelo de datos o entidad-relación documentado | ◐ | ✓ | ◐ | ◐ | ◐ | ✓ | ✓ |
| Modelado formal BPMN | — | — | — | — | — | ✓ | — |

## 5. Calidad y validación

| Característica | Sencif 1.0.0 | Spec Kit 1.4.9 | OpenSpec 2.3.0 | BMAD 7.2.1 | Superpowers 7.0.2 | AIUP core 3.28.0 | Spec-Driven Template f4434fc |
|---|---|---|---|---|---|---|---|
| Criterios de aceptación | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Ejecución de pruebas | ✓ | ✓ | ◐ | ✓ | ✓ | ✓ | ✓ |
| Pruebas de regresión | ✓ | ✓ | ◐ | ✓ | ✓ | ◐ | ✓ |
| TDD obligatorio como regla general | — | ◐ | — | ◐ | ✓ | ◐ | ✓ |
| Auditoría de cobertura de especificaciones | ◐ Validación de criterios y trazabilidad | ✓ | ✓ | ◐ TEA | ◐ | ✓ | ✓ |
| Generación de configuración de linters | — | — | — | — | — | — | ✓ |
| Revisión especializada mediante subagentes | — | ◐ | — | ✓ | ✓ | ✓ | — |

## 6. Contexto y proyectos existentes

| Característica | Sencif 1.0.0 | Spec Kit 1.4.9 | OpenSpec 2.3.0 | BMAD 7.2.1 | Superpowers 7.0.2 | AIUP core 3.28.0 | Spec-Driven Template f4434fc |
|---|---|---|---|---|---|---|---|
| Estado del procedimiento persistente | ✓ | ✓ | ✓ | ✓ | ◐ | ✓ | ✓ |
| Continuación en sesiones nuevas | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Adopción de proyectos existentes | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Reconstrucción de especificaciones desde código existente | — | ◐ | ◐ | ◐ | — | ✓ | — |
| Diagnóstico del entorno de desarrollo | ✓ | ✓ | ◐ | ✓ | ◐ | ◐ | ◐ |

## 7. Instalación, configuración y automatización

| Característica | Sencif 1.0.0 | Spec Kit 1.4.9 | OpenSpec 2.3.0 | BMAD 7.2.1 | Superpowers 7.0.2 | AIUP core 3.28.0 | Spec-Driven Template f4434fc |
|---|---|---|---|---|---|---|---|
| CLI propia | — | ✓ | ✓ | ✓ | — | — | — |
| Instalación | Archivos | CLI | CLI | Instalador | Plugin | Skills / plugins | Plantilla GitHub |
| Actualización mediante herramientas propias | — | ✓ | ✓ | ✓ | ✓ | ◐ | — |
| Configuración centralizada del framework | ◐ current.conf | ✓ | ✓ | ✓ | ◐ | ◐ | ◐ |
| Perfiles separados de estilo y verbosidad | — | — | — | ◐ | — | — | — |
| Gestión automatizada de Git | — | ◐ Extensión | — | ✓ | ✓ | ◐ | ✓ |
| Automatización específica mediante CI/CD | — | ◐ | ◐ | ◐ | — | ✓ Werkstatt | — |
| Ecosistema de extensiones o plugins | — | ✓ | ◐ | ✓ | ◐ | ✓ | — |
| Sin dependencias añadidas al código de aplicación por el núcleo | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Licencia | MIT | MIT | MIT | MIT | MIT | Apache 2.0 | MIT |

## Fuentes de partida para la verificación

Las rutas en `main` sirven para localizar documentos; para la publicación deben sustituirse por referencias inmutables de la versión evaluada, cuando estén disponibles.

- Sencif: [README](https://github.com/Sencif/Sencif/blob/main/README.md), [procedimiento](https://github.com/Sencif/Sencif/blob/main/.agents/index.md), [trace](https://github.com/Sencif/Sencif/blob/main/.agents/skills/trace/SKILL.md), [documentation](https://github.com/Sencif/Sencif/blob/main/.agents/skills/documentation/SKILL.md).
- Spec Kit: [repositorio](https://github.com/github/spec-kit), [documentación](https://github.github.io/spec-kit/), [converge](https://github.com/github/spec-kit/blob/main/templates/commands/converge.md), [proyectos existentes](https://github.com/github/spec-kit/blob/main/docs/how-to/existing-projects.md).
- OpenSpec: [repositorio](https://github.com/Fission-AI/OpenSpec), [workflows](https://github.com/Fission-AI/OpenSpec/blob/main/docs/workflows.md), [proyectos existentes](https://github.com/Fission-AI/OpenSpec/blob/main/docs/existing-projects.md), [skills](https://github.com/Fission-AI/OpenSpec/tree/main/skills).
- BMAD Method: [repositorio](https://github.com/bmad-code-org/BMAD-METHOD), [documentación](https://docs.bmad-method.org/), [configuración](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/configuration.md), [skills](https://github.com/bmad-code-org/BMAD-METHOD/tree/main/skills), [licencia](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/LICENSE). TEA se refiere a Test Architecture; verificar su versión y disponibilidad como módulo antes de atribuir capacidades al núcleo.
- Superpowers: [repositorio](https://github.com/obra/superpowers), [skills](https://github.com/obra/superpowers/tree/main/skills), [TDD](https://github.com/obra/superpowers/blob/main/skills/test-driven-development/SKILL.md), [verificación](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md).
- AI Unified Process: [README](https://github.com/AI-Unified-Process/marketplace/blob/main/README.md), [workflow](https://github.com/AI-Unified-Process/marketplace/blob/main/docs/workflow.md), [casos de uso UML](https://github.com/AI-Unified-Process/marketplace/blob/main/aiup-core/skills/use-case-diagram/SKILL.md), [modelo de entidades](https://github.com/AI-Unified-Process/marketplace/blob/main/aiup-core/skills/entity-model/SKILL.md), [ingeniería inversa](https://github.com/AI-Unified-Process/marketplace/blob/main/aiup-core/skills/reverse-engineer/SKILL.md), [Werkstatt](https://github.com/AI-Unified-Process/marketplace/blob/main/docs/werkstatt.md).
- Spec-Driven Template: [README](https://github.com/asad-haider/spec-driven-template/blob/f4434fca9fa900a4c2e34d973f22b2066bcc47dc/README.md), [skills](https://github.com/asad-haider/spec-driven-template/tree/f4434fca9fa900a4c2e34d973f22b2066bcc47dc/.agents/skills), [setup-best-practices](https://github.com/asad-haider/spec-driven-template/blob/f4434fca9fa900a4c2e34d973f22b2066bcc47dc/.agents/skills/setup-best-practices/SKILL.md), [verify-slice](https://github.com/asad-haider/spec-driven-template/blob/f4434fca9fa900a4c2e34d973f22b2066bcc47dc/.agents/skills/verify-slice/SKILL.md).

## Revisión antes de publicación

- Verificar las 53 filas y sus valoraciones con evidencia individual, no solo el README general. Las valoraciones preliminares, incluidas las de Sencif, pueden necesitar corrección. Precisar los criterios ambiguos y usar `?` si la evidencia no permite una conclusión. No transformar ausencia de evidencia en una negación categórica.
- Diferenciar la existencia de documentos persistentes de la independencia de contexto como propiedad comprobada; distinguir compatibilidad declarada de compatibilidad probada con agentes y modelos. No confundir la validación de criterios de aceptación con una auditoría automatizada de cobertura.
- Distinguir las capacidades del núcleo de las extensiones y los plugins opcionales. No equiparar automáticamente formatos, mecanismos o alcances diferentes.
- Añadir la fecha de revisión y una referencia inmutable para cada evidencia. Cuando se actualice una versión, revisar las celdas afectadas y no cambiar únicamente la cabecera.
- Mantener equivalencia semántica entre el contenido español e inglés. La tabla esencial debe ser consultable sin JavaScript. Respetar la arquitectura estática del sitio y sus requisitos de accesibilidad y SEO.
- La elección del requisito, la intención, el plan, los recursos de diseño y la implementación corresponden al procedimiento de Sencif; este Markdown no los sustituye ni autoriza su ejecución.
