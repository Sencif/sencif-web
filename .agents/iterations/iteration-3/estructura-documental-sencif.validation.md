# Informe de validación: Estructura documental de Sencif

## Resultado

Revisión del **29 de noviembre de 2026**: los seis criterios de éxito se cumplen en las páginas locales y escenarios comprobados. Las seis rutas bilingües respondieron con HTTP 200; se comprobaron 62 destinos internos únicos en conjunto, recursos locales, metadatos, anclas, navegación, cambio de idioma, foco por teclado y 60 combinaciones de página y anchura, sin desbordamiento horizontal. No quedan comprobaciones fallidas en la ejecución final.

La guía identifica la documentación disponible en el árbol de trabajo de Sencif Web basado en `2260dfa`. Los registros de la iteración 2 seleccionados para los extractos no están en ese commit y sus archivos originales siguen en el repositorio privado. La revisión es una base documental del proyecto, no una release de Sencif.

## Criterios de éxito

1. **Función y relación de los documentos — Cumplido.** Se contrastó el contenido con `AGENTS.md`, `.agents/index.md`, `.agents/project-definition.md`, la intención y la configuración activa. La guía muestra el punto de entrada, las instrucciones operativas, la orientación transversal, el catálogo, `.agents/` y los registros de iteración con sus funciones diferenciadas.
2. **Planes, tareas, validación, diagramas y mapa — Cumplido.** La guía describe cómo se complementan estos documentos y muestra extractos seleccionados de los registros reales de la iteración 2, sin reproducir la normativa completa. Se contrastaron los extractos con el plan, las tareas, el informe, los dos diagramas de T-001 y `code-map.md`.
3. **Trazabilidad navegable — Cumplido.** La secuencia REQ-002 → UC-001 → T-001 → las dos guías de trabajo enlaza con extractos públicos mediante anclas estables y con las páginas de código del sitio. Se añadió el ancla estable `req-004` al requisito para que el plan y el mapa lo enlacen directamente. Las 17 rutas internas únicas de cada guía documental, incluidas sus anclas, se resolvieron. Los extractos señalan la ruta original y que los archivos fuente requieren acceso al repositorio privado.
4. **Ejemplos y base documental — Cumplido.** El ejemplo se identifica como un registro real seleccionado del desarrollo de Sencif Web. Las tarjetas se presentan como explicaciones, y la guía aclara que la revisión del proyecto no constituye una release ni una afirmación sobre todos los proyectos Sencif.
5. **Equivalencia y navegación bilingües — Cumplido.** Las dos guías tienen los mismos cinco identificadores de sección y siete identificadores de extracto, y contienen los mismos identificadores documentales requeridos. Se abren desde las navegaciones de escritorio y móvil y desde las tarjetas de ambas portadas. El cambio de inglés a español y de español a inglés conservó `#traceability` y cargó el idioma correspondiente.
6. **Rutas, recursos, metadatos y presentación — Cumplido en los escenarios locales.** Las seis páginas tienen un `h1`, idioma, descripción, canonical y alternates de idioma correctos. Las 62 rutas internas únicas y los recursos estáticos comprobados respondieron sin fallos; no faltan destinos de ARIA ni textos alternativos. Chromium no registró errores de consola, errores de página ni solicitudes fallidas. En 320, 390, 640, 720, 768, 940, 941, 1024, 1120 y 1440 px no hubo desbordamiento horizontal en ninguna de las seis páginas. El menú móvil abrió con Enter y mostró un foco de `3px`.

## Comprobaciones y evidencias

- Los resultados estructurados de las rutas, recursos, metadatos, anclas, anchuras, selector y teclado están en [browser-validation.json](artifacts/browser-validation.json).
- Capturas revisadas visualmente: [guía inglesa en escritorio](artifacts/structure-desktop-en.png) y [guía española en móvil](artifacts/structure-mobile-es.png).
- Instantáneas de página de Playwright para la guía inglesa en escritorio y la guía española en móvil: [inglés](artifacts/page-2026-11-29T12-06-32-391Z.yml) y [español](artifacts/page-2026-11-29T12-12-30-419Z.yml).
- Los seis diagramas de tarea se generaron desde sus fuentes actuales con PlantUML 1.2024.3 y Java 21.0.1; PlantUML detectó Graphviz 2.44.1. Los SVG se analizaron como XML, tienen raíz SVG y no contienen errores de PlantUML. Se comprobaron los enlaces relativos de código y sus destinos.
- El cambio de idioma usa el listener existente en `docs/assets/language-switcher.js`; la revisión del código confirmó que conserva el fragmento y retorna sin modificar el enlace cuando no existe fragmento.
- La jerarquía, los enlaces del plan y las tareas, las anclas estables, los resúmenes publicados y la nueva rama del [mapa acumulado](../code-map.md) se contrastaron entre sí.
- La muestra requerida de Playwright CLI completó texto, clic y resultado `Result: environment-ok`; las páginas del sitio se probaron después con Playwright CLI 0.1.25 y Chromium headless 158.

## Comprobaciones no ejecutadas y límites

- No se ejecutaron Firefox ni WebKit: sus runtimes de Playwright no estaban disponibles en la caché local.
- No se ejecutó una auditoría automática completa de WCAG 2.2 AA. Las comprobaciones cubren estructura y títulos, referencias ARIA, textos alternativos, foco, teclado, idioma, enlaces, recursos y desbordamiento; no certifican conformidad completa.
- No se publicó el sitio ni se comprobó desde Internet la URL prevista de GitHub Pages. La validación corresponde al servidor HTTP local.
- No se abrieron los originales privados desde la web pública. El visitante puede recorrer los extractos seleccionados incluidos en la guía; el acceso a los archivos originales requiere acceso al repositorio.
- La vista previa del editor y la apertura de código desde un visor SVG interactivo no se comprobaron. Los enlaces relativos sí se verificaron en los SVG generados y contra sus rutas locales.

## Entorno de verificación

| Grupo | Herramienta o capacidad | Necesidad | Versión y estado | Evidencia o límite |
| --- | --- | --- | --- | --- |
| General | Git | Requerida | 2.56.0 — operativo | La raíz y el estado de trabajo del repositorio se consultaron correctamente. |
| General | PlantUML, Java y Graphviz | Requerida | PlantUML 1.2024.3, Java 21.0.1, Graphviz 2.44.1 — operativos | La muestra generó SVG con enlace relativo y los seis SVG actuales se generaron y revisaron. PlantUML proviene de la extensión local de VS Code. |
| Proyecto | Node.js, Playwright CLI y Chromium | Requerida | Node 24.22.3, CLI 0.1.25, Chromium headless 158 — operativos | La muestra de interacción y las comprobaciones locales de las seis páginas finalizaron correctamente. |
| Proyecto | Servidor HTTP estático | Requerido para esta validación | Python 2.7.12 `SimpleHTTPServer` — operativo | Sirvió `docs/` por loopback para los recorridos del navegador. |
| Proyecto | Firefox y WebKit de Playwright | Condicionada a disponibilidad | No disponibles en la caché — no ejecutados | No se descargaron runtimes. |
| Editor | Vista previa PlantUML y visor SVG con apertura de enlaces | Recomendada | Pendiente de comprobación visual en el editor | Los SVG se validaron por generación, estructura XML y enlaces relativos; no se comprobó el perfil activo del editor. |
