# Validación: Skills de apoyo de Sencif

**Intención:** [Skills de apoyo de Sencif](../../intention-catalog/skills-de-apoyo-sencif/skills-de-apoyo-sencif.md).  
**Requisito:** [REQ-005](../../project-definition.md#req-005).  
**Fecha:** 29 de noviembre de 2026.

## Criterios de éxito y resultados

1. **Propósito y momento de uso de las cinco skills — superado.** Se contrastaron las descripciones de project-definition, environment, intention, documentation y trace con los cinco archivos versionados de origen. La guía explica en qué actividad aporta apoyo cada una, sin atribuirles mecanismos o funciones ajenos a sus fuentes.

2. **Opcionalidad e invocación dependiente del agente — superado.** Ambas páginas dicen que las skills son opcionales y que no todos los agentes las admiten. La invocación se remite a las instrucciones del agente y sus nombres no se presentan como comandos de terminal ni como sintaxis universal.

3. **Diferencia entre documentation y trace — superado.** documentation se describe como exportación de requisitos y trazabilidad en Markdown, CSV y PDF; trace, como consulta de solo lectura. Se aclara que el informe refleja registros y evidencias disponibles, no ejecuta pruebas ni verifica por sí mismo la implementación.

4. **Capacidades actuales y futuras — superado.** La guía identifica como disponibles las cinco skills de la copia de referencia. Indica que las fuentes consultadas no especifican un catálogo de capacidades futuras y no atribuye funciones no documentadas.

5. **Equivalencia bilingüe, navegación y adaptación — superado.** Las páginas inglesa y española contienen las cinco skills, las mismas secciones y las mismas distinciones. Las rutas alternas se enlazan mutuamente. Los enlaces locales y fragmentos se revisaron en ocho páginas HTML: 198 referencias a archivos o anclas resuelven y no hay identificadores duplicados. El selector cambió de idioma en ambos sentidos conservando los fragmentos #documentation-vs-trace y #invocation.

   La guía se abrió desde la navegación de escritorio inglesa, desde las tarjetas de ambas portadas y desde el menú móvil español. En móvil, Tab alcanzó el enlace para saltar al contenido y el control del menú; Enter abrió el menú y el enlace llevó a la guía española. No se detectó desbordamiento horizontal a 320, 360, 390, 768, 1024 ni 1440 píxeles en ninguno de los idiomas. El acceso a la guía, su CSS, su JavaScript y el logotipo devolvió HTTP 200 bajo el prefijo local /sencif-web/; también se conservó el fragmento al cambiar de idioma bajo ese prefijo.

## Evidencia de navegador

- CLI: Playwright CLI 0.1.25 con Headless Chromium 158.0.0.0 y servidor estático local http-server 14.1.1.
- Consola del sitio: cero errores y cero advertencias.
- Resumen detallado de rutas, tamaños, respuestas y referencias: [browser-validation.json](artifacts/browser-validation.json).
- Revisión visual: [captura de escritorio en inglés](artifacts/skills-desktop-en.png) y [captura móvil en español](artifacts/skills-mobile-es.png).

## Diagramas

PlantUML 1.2024.3, con Java 21.0.1 y Graphviz 2.44.1, generó los seis SVG desde sus fuentes .puml. Los SVG se analizaron como XML, no contienen mensajes de error y todos sus enlaces relativos a código o fuentes de diagramas resuelven desde artifacts/. Se verificaron los diagramas de [T-001](artifacts/T-001-components.svg), [T-002](artifacts/T-002-components.svg) y [T-003](artifacts/T-003-components.svg), junto con sus respectivos diagramas de secuencia enlazados en las tareas.

## Pruebas no ejecutadas y limitaciones

- No se encontraron manifiestos ni archivos de pruebas o configuración de un runner de aplicación; no se ejecutó una suite unitaria o de integración. Las comprobaciones ejecutadas fueron de enlaces, contenido, navegador y generación de diagramas.
- El primer intento de abrir la página de muestra de Playwright terminó con connection-refused porque el servidor temporal no seguía escuchando. La comprobación se repitió con http-server 14.1.1; el CLI abrió la página, rellenó el campo, pulsó el botón y confirmó Result: environment-ok.
- No quedan comprobaciones fallidas de los criterios de esta intención.

## AI Agent Participation

| Agent | Provider | Model | Activities | Date |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 | Planificación, revisión de fuentes, implementación bilingüe, validación de navegador y diagramas, actualización del mapa de código y documentos de la iteración | 2026-11-29 |
