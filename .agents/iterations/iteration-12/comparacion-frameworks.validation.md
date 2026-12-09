# Validación — Comparación de frameworks

## Estado

Incremento local completado conforme al [plan aprobado](comparacion-frameworks.plan.md), para [REQ-013](../../project-definition.md#req-013), [REQ-007](../../project-definition.md#req-007) y [REQ-008](../../project-definition.md#req-008). Las cinco [tareas](comparacion-frameworks.tasks.md) incluyen trazabilidad y diagramas PlantUML/SVG. Se conserva la evidencia de los criterios 1 a 9 y se completan los recorridos y la revisión visual de los criterios 10 a 15. La validación se limita al alcance documental y al motor indicado; no acredita publicación ni ejecución comparativa de los siete frameworks.

## Criterios de éxito de la intención

| # | Resultado | Comprobaciones y evidencia |
|---|---|---|
| 1 | Cumplido localmente | Comparación enlazada en las cabeceras desktop y móvil de las catorce páginas; rutas inglesa y española equivalentes. La regresión general pasó 112 escenarios y la prueba específica comprobó selector, idioma y conservación de `#method`. |
| 2 | Cumplido | [Referencias oficiales confirmadas](artifacts/version-verification.json): cinco releases, manifiesto aiup-core 3.28.0 y commit completo de Spec-Driven Template; su lista pública de releases respondió vacía. Cada cabecera de columna muestra versión/commit, con ficha que incorpora commit completo y fecha. |
| 3 | Cumplido | [Pruebas de navegador](artifacts/browser-comparison-results.json): siete frameworks y siete categorías seleccionados, diferencias apagado; el botón de reinicio restaura exactamente ese estado. Filtro de categoría con diez criterios de instalación y caso de cero categorías. |
| 4 | Cumplido | Cero frameworks oculta tabla y muestra invitación localizada; uno muestra sus 53 filas y única columna, con filtro de diferencias deshabilitado y desmarcado. |
| 5 | Cumplido | Spec Kit/Template comparten descriptor de enfoque aunque difieran las notas: la fila se oculta. MIT/MIT se oculta; MIT/Apache se muestra. D/D y U/U se ocultan; D/U se muestra. La selección Sencif/Spec Kit/OpenSpec produjo las 34 filas esperadas mediante contraste del conjunto exacto de IDs. |
| 6 | Cumplido | 53 criterios con definición y alcance bilingües; leyenda D/P/U, hechos descriptivos separados de valoraciones documentales, condiciones del núcleo y de extensiones. Revisión editorial sin puntuaciones ni clasificación global. |
| 7 | Cumplido dentro del alcance documental declarado | [Registro por celda](artifacts/comparativa-frameworks-evidencias.md): 371 entradas con referencia, fecha, justificación, límites y fuentes fijadas al commit evaluado; inventario de 74 archivos oficiales utilizados con SHA de blob. Se consultó también la constitución interna del desarrollo de Spec Kit, que se descartó como obligación para adoptantes. No se asignan versiones a plugins externos no evaluados. |
| 8 | Cumplido | Fecha de revisión visible, sin identificar estas versiones como las últimas disponibles. 118 celdas indican evidencia insuficiente, que no equivale a ausencia. Se precisaron las valoraciones de definición/requisitos de BMAD, consulta de Spec Kit, ejecución continua de OpenSpec y CI/CD de BMAD. |
| 9 | Cumplido localmente | Contenido en HTML, consultable sin JavaScript en ambos idiomas y bajo `/` y `/sencif-web/`; controles inactivos ocultos. Teclado, región de tabla desplazable, diez anchos y fuentes estáticas comprobados. Datos y autoría opcional separados; ensayo en memoria con un octavo framework y un criterio adicional. |
| 10 | Cumplido localmente | Contenedor específico con ancho de ventana menos márgenes de 12, 16 o 24 px, según resolución; regiones de 296 a 1872 px. [Recorridos](artifacts/browser-comparison-scroll-results.json) y [revisión visual](artifacts/revision-visual-matriz.md) en las seis resoluciones y ambos idiomas. |
| 11 | Cumplido localmente | Encabezados sticky con nombres y versiones comprobados al inicio, mitad y final; geometría, comprobación del elemento situado bajo el punto de interacción y capturas revisadas. No se crean cabeceras duplicadas. |
| 12 | Cumplido localmente | Columna de criterios sticky a la izquierda; posición y acceso comprobados en los nueve cruces de desplazamiento de cada configuración, también tras filtrar y restablecer. |
| 13 | Cumplido localmente | Región limitada a la altura útil de la ventana: el borde inferior y su mecanismo horizontal permanecen accesibles en todas las zonas. Flechas/PageDown con foco visible, rueda en escritorio y gestos táctiles CDP en tableta/móvil. Se comprueba cada eje cuando tiene desbordamiento real. |
| 14 | Cumplido localmente | Primera columna Sencif y última Template completas en sus extremos en todos los tamaños; foco a sus fuentes desde el extremo opuesto, sin capas que impidan su acceso. Restablecer devuelve también el desplazamiento al origen. Confirmación adicional del responsable de que ambos extremos ya se ven correctamente. |
| 15 | Cumplido localmente | Doce configuraciones de idioma/resolución, 612 posiciones y 108 capturas revisadas, con filtros, selección individual/múltiple, reinicio y estado vacío. Proporciones móviles corregidas tras la revisión visual; cuerpo de 14,08 px. Ocho configuraciones adicionales de recorrido sin JavaScript incluidas en esas 612 posiciones. |

## Ejecución ampliada y revisión visual

La reanudación del 2026-12-09 conserva los siete frameworks, sus versiones, los 53 criterios, las 371 celdas y las fuentes revisadas. El cambio funcional se centra en el ancho, la región desplazable y la retención de referencias; el botón de restablecer también devuelve ambos ejes al origen.

- `playwright-cli --raw run-code --filename tests/browser-comparison-scroll.js` — correcto en Microsoft Edge 158.0.4370.61: [resultados](artifacts/browser-comparison-scroll-results.json) sin errores. Ambos idiomas a 1440 × 900, 1920 × 1080, 768 × 1024, 1024 × 768, 390 × 844 y 320 × 568. Se verifican nueve posiciones con todos los frameworks y se repiten con uno, varios, categorías/diferencias y reinicio: 540 posiciones. Ocho configuraciones sin JavaScript, con ambas bases e idiomas a 1440 × 900 y 320 × 568, añaden 72 posiciones.
- Acceso a las fuentes de Sencif y Template mediante foco desde el extremo opuesto; teclado con foco visible y desplazamiento real mediante rueda o gestos táctiles CDP en ambos ejes. Se espera al final de la inercia antes de cambiar de interacción. No se sustituye esta comprobación por asignaciones de `scrollLeft`, utilizadas únicamente para situar los recorridos y las capturas.
- Se abrieron las doce hojas de contacto de las 108 capturas. [Registro de revisión visual](artifacts/revision-visual-matriz.md): nombres de capturas y hojas, dimensiones y observaciones por resolución sobre márgenes, legibilidad, asociación de filas y columnas y acceso a los extremos. Se revisaron además capturas individuales durante el diagnóstico. A 1920 px caben todos los frameworks: no se fuerza desplazamiento horizontal innecesario.
- Regresión específica [browser-comparison.js](artifacts/browser-comparison-results.json), general [browser-seo.js](artifacts/browser-seo-final-results.json) y cabecera [browser-github-stars.js](artifacts/browser-stars-final-results.json): 18 grupos, 112 escenarios y seis escenarios, respectivamente, correctos. La prueba específica incluye la altura limitada y el encabezado persistente, manteniendo los filtros originales.
- `py -3 tests/seo.py`, `py -3 tools/render_comparison.py --check` y las catorce pruebas unittest SEO — correctos. Las páginas, los datos y el registro siguen siendo coherentes; no hay cambios de fuentes ni resultados.
- PlantUML 1.2024.3: diez SVG generados a partir de diez fuentes PUML; los diagramas afectados se actualizan para representar la región, los recorridos y el reinicio. XML, ausencia de errores y enlaces relativos comprobados, junto con enlaces Markdown, requisitos, anclas y ensayo de extensibilidad; [recuento de integridad actualizado](artifacts/integrity-results.json).

El diagnóstico actual verificó de nuevo Windows 10.0.19045, PowerShell 5.1, Git 2.56.0.windows.2, Python 3.14.10, Node 24.22.3, Playwright CLI 0.1.25 y Edge 158.0.4370.61. La muestra de `environment` produjo `Result: environment-ok`; PlantUML generó la muestra enlazada con Java y Graphviz 2.44.1. Las capacidades de interfaz del editor siguen sin verificarse.

Durante esta ampliación fallaron intentos de prueba que se corrigieron antes de la ejecución final: se esperaba desplazamiento horizontal en selecciones que ya cabían completas; la espera de `requestAnimationFrame` no terminaba con JavaScript desactivado; la inercia táctil emulada podía seguir moviendo la región al comenzar otra comprobación. Se corrigieron esas esperas y se registró la ejecución final sin errores. La revisión visual inicial de 320 px detectó palabras demasiado fragmentadas en el criterio; se ampliaron sus proporciones a 128 px, manteniendo 160 px para un framework completo. La limitación de permisos al regenerar el registro documental se resolvió ejecutando la herramienta con el acceso necesario.

## Ejecución inicial conservada

- `py -3 tests/seo.py` — correcto: catorce páginas, enlaces internos, fragmentos, recursos, títulos, descripciones, canónicas, alternas y sitemap.
- `py -3 -m unittest discover -s tests -p 'test_*.py' -v` — correcto: 14/14 regresiones SEO. La primera ejecución en sandbox falló al crear/limpiar sus copias en Temp; la ejecución con el acceso necesario pasó.
- `playwright-cli -s=iteration12-regression run-code --filename tests/browser-seo.js` — correcto: 112 escenarios en Microsoft Edge 158.0.4370.61, catorce páginas, ambos idiomas, JavaScript activado/desactivado, 390/1440 px, dos bases y sitemap.
- `playwright-cli -s=iteration12 --raw run-code --filename tests/browser-comparison.js` — correcto: dieciocho grupos de comprobaciones, errores vacíos. Diez anchos por idioma: 320, 390, 768, 980, 1024, 1120, 1240, 1280, 1440 y 1920 px. La [salida JSON](artifacts/browser-comparison-results.json) conserva el resultado. Capturas enlazadas desde T-004; revisión visual de la cabecera, filtros y matriz con la identidad aprobada.
- `playwright-cli -s=iteration12-stars --raw run-code --filename tests/browser-github-stars.js` — correcto: seis escenarios de respuesta/caché, caché vencida y menú español, singular español, respuesta inválida, fallo de red y caché vencida con API no disponible; conserva el enlace oficial.
- `py -3 tools/render_comparison.py --check` — correcto: las dos páginas y el registro coinciden con los datos revisados. El helper es de autoría y no se ejecuta al publicar ni visitar el sitio.
- PlantUML 1.2024.3 con Java y Graphviz 2.44.1 — ocho SVG generados a partir de sus ocho PUML. Comprobación adicional de XML, ausencia de errores y enlaces relativos de código; resultados finales de integridad registrados al cierre.
- Integridad documental y extensibilidad: 53 criterios, 371 celdas, 74 fuentes con commit correspondiente y 118 resultados U; 1.000 enlaces Markdown válidos en plan, tareas, validación, registro y mapa. Ensayo en memoria de ocho frameworks y 54 criterios: 432 celdas en cada idioma, sin alterar los datos originales. Ocho SVG válidos con 63 enlaces relativos existentes; el conteo final se conserva en [integrity-results.json](artifacts/integrity-results.json).
- Contraste calculado para etiquetas D/P/U, enlaces y botón de reinicio: 7,29:1; 7,89:1; 8,02:1 y 5,51:1, por encima de 4,5:1 en esos pares de colores. No equivale a una auditoría de todo el sitio.
- Revisión semántica de los nombres, alcances, notas y metodología en español e inglés: mismos 53 criterios y 371 códigos de resultado. Las notas son localizadas y no intervienen en el filtro de diferencias.

## Entorno comprobado

| Grupo | Herramienta / capacidad | Necesidad | Versión y destino | Estado y evidencia |
|---|---|---|---|---|
| General | Git | Requerida | 2.56.0.windows.2, Windows 10.0.19045 X64 | Operativo; lectura de repositorio, estado y diferencias. |
| General | PlantUML, Java y Graphviz | Requerida | JAR local de jebbs.plantuml-2.18.1; PlantUML 1.2024.3, Graphviz 2.44.1 | Operativos; muestra Source/Result con enlace relativo y generación de diagramas. |
| Proyecto | Python | Requerida para herramientas de este repositorio | 3.14.10, perfil local | Operativo; servidor loopback, SEO, unittest y autoría. |
| Proyecto | Node / Playwright CLI | Requerida para navegador | Node 24.22.3, CLI 0.1.25, perfil local | Operativos tras permitir sus registros de daemon. Muestra de la skill environment: rellenar Test text, pulsar Check y observar Result: environment-ok. |
| Proyecto | Microsoft Edge | Requerida para pruebas disponibles | 158.0.4370.61, sesión dedicada | Operativo; pruebas específicas y regresión completa. |
| Proyecto | Firefox / WebKit | Condicionada a disponibilidad | Sin binarios de estos motores en el inventario local | No ejecutados; no se instalaron navegadores. |
| Editor | Preview PlantUML y navegación interactiva de SVG | Recomendadas | Editor activo no determinado con fiabilidad | No verificadas en la interfaz del editor; la generación CLI y destinos relativos se comprueban por separado. |

## Fallos corregidos y límites

La primera prueba de 320 px detectó que los textos `.sr-only` dentro de enlaces de celdas podían ampliar el área desplazable del documento. Se añadió `position: relative` a la región de tabla para contenerlos; la repetición pasó los diez anchos sin desbordamiento de página. El desplazamiento horizontal de la tabla es intencional, etiquetado y accesible por teclado.

La primera generación PlantUML rechazó una flecha de dependencia de componentes dentro de una secuencia. Se sustituyó por una nota de aplicación de estilos; los ocho diagramas se regeneraron correctamente.

Los primeros intentos de Playwright y del helper encontraron las protecciones del sandbox sobre registros de usuario y `.agents`; se repitieron con el acceso necesario. La muestra mínima de navegador registró un favicon 404 porque la página de diagnóstico no incluye uno; su interacción requerida sí pasó.

Las pruebas de teclado, estructura, foco, adaptación y contraste son comprobaciones acotadas, no certificación WCAG completa. No se ejecutó lector de pantalla ni pruebas en Firefox/WebKit. La investigación es documental, sin ejecutar ni medir rendimiento, productividad o compatibilidad efectiva de los siete frameworks. La incertidumbre indicada en la matriz es parte del resultado, no una prueba pendiente presentada como superada.

No se actualizó el alojamiento público ni se declara validada allí esta nueva sección. La publicación futura requiere la autorización expresa establecida en la definición global. El incremento está preparado y validado localmente; no se requiere una nueva publicación para estas pruebas.

## Participación de agentes de IA

| Agente | Proveedor | Modelo | Actividades | Fecha |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 | Revisión de instrucciones, definición, intención, requisitos y mapa; planificación inicial y revisión del plan aprobado; investigación de fuentes oficiales, registro por celda, implementación bilingüe y filtros; comprobación del entorno, pruebas de navegador y regresión SEO; generación y revisión de PlantUML/SVG; documentación de tareas, validación y actualización del mapa acumulado. Reanudación con plan ampliado aprobado: comprobación de requisitos, anclas, cobertura y referencias visuales; verificación funcional de Playwright/Edge y PlantUML; adaptación de anchura, desplazamiento y reinicio; ampliación de pruebas, 612 posiciones comprobadas y revisión efectiva de 108 capturas en doce hojas de contacto, con corrección de proporciones móviles; regresiones, actualización de diez diagramas, comprobación de integridad y extensibilidad, cierre de tareas e informe y actualización de trazabilidad de UC-004/T-005 en el mapa acumulado. Variante exacta del modelo desconocida. | 2026-12-09 |
