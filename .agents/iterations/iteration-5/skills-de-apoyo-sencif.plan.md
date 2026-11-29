# Plan de trabajo: Skills de apoyo de Sencif

## Referencias y alcance

- Intención: [Skills de apoyo de Sencif](../../intention-catalog/skills-de-apoyo-sencif/skills-de-apoyo-sencif.md).
- Definición global: [REQ-005](../../project-definition.md#req-005).
- Fecha de planificación: 29 de noviembre de 2026.

La iteración publicará una guía bilingüe sobre las cinco skills incluidas en la versión de referencia suministrada: project-definition, environment, intention, documentation y trace. Explicará qué actividad apoya cada una, cuándo conviene utilizarla, su carácter opcional y que la invocación depende del mecanismo que admita cada agente. No fijará sintaxis ni presentará los nombres como comandos de terminal.

La guía diferenciará las capacidades documentadas en esta versión de las capacidades futuras no especificadas y explicará que documentation exporta requisitos y trazabilidad en Markdown, CSV y PDF, mientras que trace consulta el conocimiento registrado en modo de solo lectura. El contenido se ofrecerá en inglés y español y se alcanzará desde la navegación y las portadas.

El alcance se limita a REQ-005. No se expondrá automáticamente .agents ni se modificarán las skills que contiene.

## Reutilización y punto de partida

El [mapa acumulado](../code-map.md) aún no contiene una rama para REQ-005. Se contrastaron las portadas y guías existentes en ambos idiomas, la navegación de escritorio y móvil, la hoja compartida docs/assets/site.css y el selector docs/assets/language-switcher.js. Se reutilizarán su estructura, estilos, enlaces de idioma y navegación nativa. En las páginas existentes, Skills aparece como contenido pendiente.

Las páginas nuevas serán docs/skills.html y docs/es/skills.html. Ambas utilizarán los recursos compartidos y ofrecerán enlaces alternos equivalentes. Los documentos fuente de las skills permanecerán en .agents/ y no se enlazarán como contenido publicado.

## Casos de uso

<a id="uc-001"></a>
### UC-001 — Comprender las skills disponibles y su uso

**Actor:** persona visitante.

La persona identifica el propósito y el momento de uso de cada una de las cinco skills de la versión de referencia, entiende que son opcionales y consulta el mecanismo de invocación que admita su agente, sin asumir compatibilidad universal ni una sintaxis común.

**Requisito:** [REQ-005](../../project-definition.md#req-005).

<a id="uc-002"></a>
### UC-002 — Distinguir documentación exportada de consulta de trazabilidad

**Actor:** persona visitante.

La persona distingue la exportación de requisitos y matriz de trazabilidad de documentation de la consulta de solo lectura de trace, y entiende qué capacidades están documentadas actualmente y cuáles no se atribuyen a versiones futuras.

**Requisito:** [REQ-005](../../project-definition.md#req-005).

<a id="uc-003"></a>
### UC-003 — Navegar la guía en inglés o español

**Actor:** persona visitante.

La persona llega a la guía desde la navegación o portada, utiliza teclado y selector de idioma, y puede abrir la página equivalente en la otra lengua.

**Requisito:** [REQ-005](../../project-definition.md#req-005).

## Tareas propuestas

### T-001 — Crear la guía bilingüe de las cinco skills

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002).

Crear las páginas inglesa y española con propósito, cuándo utilizar cada skill y límites documentados. Explicar la invocación como dependiente del agente y no obligatoria, diferenciar documentation de trace y no inventar capacidades futuras. Incorporar metadatos descriptivos, navegación común y enlaces alternos de idioma.

### T-002 — Integrar la guía en la navegación del sitio

**Casos de uso:** [UC-001](#uc-001), [UC-003](#uc-003).

Enlazar la guía desde la navegación de escritorio y móvil de todas las páginas existentes, sustituir las menciones de Skills como contenido pendiente y enlazar desde las tarjetas de próximas guías de ambas portadas. Las páginas nuevas ya contienen las rutas alternas de idioma previstas en T-001.

### T-003 — Validar contenido, navegación y artefactos

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002), [UC-003](#uc-003).

Contrastar las cinco descripciones con los archivos versionados de las skills. Revisar distinciones de alcance, equivalencia lingüística, rutas, enlaces, metadatos, navegación por teclado y adaptabilidad. Ejecutar la comprobación de navegador con Playwright CLI si Chromium está disponible; generar y verificar los diagramas PlantUML y SVG requeridos para cada tarea.

## Criterios de éxito y comprobaciones previstas

1. La guía explica el propósito y el momento de uso de project-definition, environment, intention, documentation y trace. Se contrastará cada descripción con su SKILL.md suministrado.
2. La guía explica que las skills son opcionales y que el nombre y la sintaxis de invocación dependen del agente. Se comprobará que no ofrece un comando de terminal ni una sintaxis universal.
3. documentation se presenta como exportación de requisitos y trazabilidad; trace como consulta de solo lectura. Se revisarán ambas descripciones y sus límites.
4. Las capacidades actuales se distinguen de futuras capacidades no documentadas, sin atribuir funciones no confirmadas. Se revisará el texto frente al catálogo real disponible.
5. El contenido está disponible en inglés y español con equivalencia semántica y puede localizarse desde la navegación. Se comprobarán enlaces, idioma activo, selector, teclado y diseño en anchuras móvil y escritorio.

## AI Agent Participation

| Agent | Provider | Model | Activities | Date |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 | Planificación, revisión de fuentes y código reutilizable, implementación bilingüe, validación y actualización del mapa de código | 2026-11-29 |
