# Informe de validación: Independencia del agente y del contexto conversacional

## Alcance

Se verificó la implementación de [REQ-009](../../project-definition.md#req-009) conforme a la [intención](../../intention-catalog/independencia-agente-contexto/independencia-agente-contexto.md) y el [plan de trabajo](independencia-agente-contexto.plan.md). Las comprobaciones cubren las portadas, las guías del ciclo de trabajo y de estructura documental, los diagramas y sus referencias.

## Resultados por criterio de éxito

1. **Principios destacados y acceso desde la portada — cumplido.** Las dos portadas muestran los principios quinto y sexto, la llamada principal y el escenario visual de sesiones enlazado a las dos explicaciones. Chromium siguió ambos enlaces a sus secciones. Véanse [portada inglesa](../../../docs/index.html), [portada española](../../../docs/es/index.html) y las [capturas](artifacts/).
2. **Explicaciones integradas en las guías existentes — cumplido.** Las guías del ciclo contienen las condiciones y límites de la independencia del agente; las guías de estructura explican la consulta selectiva del contexto y representan el flujo. Se revisaron las versiones inglesa y española y sus anclas equivalentes.
3. **Ejemplo enlazado a artefactos reales — cumplido.** La guía de estructura presenta la traza seleccionada REQ-004 → UC-001 → T-001 y muestra las rutas de sus registros de validación, mapa y páginas fuente. Se contrastó con los documentos de la iteración 3. El ejemplo indica que la transferencia de sesión es hipotética y que los registros de proyecto son reales.
4. **Límite entre registros y escenario — cumplido.** Las dos guías identifican el relevo entre sesiones como ilustrativo y no afirman que los registros documenten una transferencia efectiva.
5. **Contexto y hechos no documentados — cumplido.** Las explicaciones indican que la continuidad requiere recuperar los documentos pertinentes y que los hechos o decisiones no registrados no se recuperan automáticamente.
6. **Límites de independencia del agente — cumplido.** Se condiciona la continuidad a las capacidades necesarias. El texto no promete compatibilidad universal, capacidades equivalentes ni resultados idénticos; se revisó en ambos idiomas.
7. **Equivalencia bilingüe y navegación accesible — cumplido en las comprobaciones ejecutadas.** Las seis rutas devolvieron HTTP 200, las anclas de las páginas equivalentes coincidieron, los enlaces de idioma conservaron la sección, los dos enlaces de principio de la portada funcionaron y el menú móvil abrió con Enter. El primer foco de teclado llegó al enlace para saltar al contenido.

## Comprobaciones ejecutadas

- Entorno utilizado: Windows con PowerShell, Visual Studio Code y Codex; Git 2.56.0, Node/npm instalados, Python 2.7.12, Java 21.0.1, PlantUML 1.2024.3 y Graphviz 2.44.1.
- Playwright CLI 0.1.25 con Chromium headless 158, servido localmente desde docs/.
- Se revisaron seis rutas en inglés y español, metadatos, idioma, encabezados principales, alternates, identificadores duplicados, referencias ARIA, texto alternativo, enlaces internos, fragmentos y recursos locales.
- Se comprobaron diez anchuras entre 320 y 1440 px en las seis páginas: 60 comprobaciones, sin desbordamiento horizontal.
- Se verificó el escenario móvil a 390 px: tres tarjetas de sesión en una fila y tres conexiones al repositorio.
- Se probaron cambios de idioma con conservación del fragmento, enlaces desde la portada, foco inicial y menú con teclado.
- PlantUML 1.2024.3 generó los seis SVG desde los seis archivos fuente. Los SVG se analizaron como XML, sus enlaces relativos se contrastaron con los archivos existentes y las referencias se conservaron.
- El navegador no registró errores de consola, errores de página, solicitudes fallidas ni errores de comprobación. La evidencia estructurada está en [browser-validation.json](artifacts/browser-validation.json); las capturas finales son [escritorio](artifacts/home-desktop-en.png) y [móvil](artifacts/home-mobile-es.png).

## Límites

La validación automatizada se ejecutó solo en Chromium headless; Firefox y WebKit no se ejecutaron. No se realizó una auditoría WCAG completa ni una prueba con lector de pantalla. Se comprobó la versión local del sitio, no su publicación en red. No se encontró ni se declara una suite de pruebas automatizadas independiente para estas páginas; se usaron las comprobaciones de navegador e interacciones descritas arriba.
