# Informe de validación: Ciclo de trabajo de Sencif

## Resultado

Revisión del **29 de noviembre de 2026**: los siete criterios de éxito del plan se cumplen en los escenarios locales ejecutados con Playwright CLI y Microsoft Edge 158.0.4370.45. Las cuatro páginas se cargaron bajo el servidor HTTP de `docs/`; se comprobaron 40 combinaciones de página y anchura, sin desbordamiento horizontal, enlaces locales fallidos ni errores o advertencias de consola.

La guía identifica la revisión `2260dfa` de Sencif Web como base de los documentos operativos y de proyecto que se consultaron. Es una revisión del proyecto, no una versión publicada del framework. No se ha seleccionado una release de Sencif.

## Criterios de éxito

1. **Flujo completo y reutilización del mapa — Cumplido.** La guía recorre selección de intención, configuración, lectura de la intención y del mapa existente, planificación, implementación, pruebas, validación y actualización de trazabilidad. Explica que el agente contrasta el código pertinente con las entradas del mapa para detectar elementos reutilizables.
2. **Orientación transversal e instrucciones operativas — Cumplido.** `project-definition.md` aparece como referencia aplicable a todas las etapas. `index.md` se identifica por separado como el procedimiento operativo del agente. El diagrama presenta la definición del proyecto fuera de la secuencia de etapas.
3. **Modos y valores de configuración — Cumplido.** El contenido cubre `first-work-plan=true` y `first-work-plan=false`, incluido el tratamiento de un plan inexistente, pendiente de revisión o ya aprobado. Se verificó contra `.agents/index.md` que `approved-plan` no pausa la ejecución continua y que la persona conserva su control en el modo con revisión previa.
4. **Responsabilidades y ejemplos — Cumplido.** La secuencia visual etiqueta las acciones de la persona y del agente. Dos ejemplos de `current.conf` ilustran ambos modos y están marcados expresamente como ejemplos, no como resultados implementados.
5. **Equivalencia y acceso bilingüe — Cumplido.** Las páginas inglesa y española contienen las mismas cuatro secciones, siete etapas, dos modos, dos ejemplos y dos tarjetas de responsabilidades. La portada enlaza a la guía en navegación de escritorio y móvil y en su tarjeta de contenidos. Playwright comprobó el cambio entre idiomas en ambas direcciones conservando `#planning-modes`.
6. **Base documental identificada — Cumplido.** Ambas páginas indican la revisión de proyecto consultada y su fecha, y aclaran que no equivale a una release de Sencif.
7. **Rutas, recursos y adaptación — Cumplido.** Las páginas declaran idioma, título, descripción, canonical y alternates correctos; tienen un `h1`, destinos locales resolubles y recursos cargados. En las cuatro páginas, `scrollWidth` coincidió con `clientWidth` a 320, 390, 640, 720, 768, 940, 941, 1024, 1120 y 1440 px.

## Comprobaciones y evidencias

- Se recorrieron `/`, `/es/`, `/how-it-works.html` y `/es/como-funciona.html`. Las solicitudes locales de páginas, recursos y destinos de navegación respondieron correctamente; no se encontraron anclas internas ausentes, referencias `aria-describedby` sin destino ni imágenes sin cargar.
- La navegación móvil se abrió en ambos idiomas y mostró el enlace a la guía. La comprobación por teclado alcanzó primero el salto al contenido, mostró un foco de `3px solid` en el control del menú, lo abrió con Enter y llegó a la guía con Tab.
- El selector cambió de inglés a español y de español a inglés, conservando `#planning-modes` y cargando el `lang` de destino correcto. La página conserva el contenido esencial en HTML estático; el JavaScript existente solo mantiene el fragmento al cambiar de idioma.
- Se bloqueó deliberadamente el único script propio del sitio y se volvieron a cargar ambas guías: el título, las siete etapas, los dos modos y los dos ejemplos siguieron presentes. El navegador registró los dos abortos previstos del script; no son errores de carga en la navegación normal.
- El [resultado estructurado del navegador](artifacts/browser-validation.json) registra rutas, metadatos, enlaces, 40 combinaciones de viewport, cambios de idioma y comprobaciones de teclado.
- Capturas de página completa: [guía inglesa en escritorio](artifacts/guide-desktop-en.png) y [guía española en móvil](artifacts/guide-mobile-es.png). Se revisaron visualmente ambas composiciones.
- PlantUML 1.2024.3 generó los seis SVG de las fuentes actuales. Java 21.0.1 ejecutó la generación con Graphviz 2.44.1. Los archivos se analizaron como XML con raíz SVG, sin mensajes de error; se comprobaron las rutas relativas de todos los enlaces a código y que sus destinos existen.
- La prueba de muestra de Playwright completó la entrada de texto, el clic y el resultado `Result: environment-ok`. La muestra generó un 404 para su favicon no declarado; no afectó a la interacción. Las cuatro páginas del proyecto terminaron sin errores ni advertencias de consola en la navegación normal.
- El mapa de código incluye REQ-002, los casos de uso con anclas estables y los enlaces a tareas y elementos actuales. Se comprobó la nueva ancla `req-002` en la definición global.

## Incidencias detectadas y corregidas

- La primera ejecución del script temporal de Playwright se detuvo antes de las comprobaciones porque una variable de ruta no estaba disponible dentro del contexto de evaluación de página. Se corrigió el script y se repitió la comprobación completa, que finalizó correctamente.
- La creación de la página añadió enlaces a la guía en ambas portadas y sustituyó la etiqueta de disponibilidad pendiente por un enlace funcional; las comprobaciones posteriores confirmaron los destinos.

## Pruebas no ejecutadas y límites

- Firefox y WebKit no se probaron. Firefox está instalado como aplicación del sistema, pero su runtime de Playwright no existe en la caché local; tampoco hay runtime WebKit. No se descargaron navegadores.
- No se ejecutó una auditoría automatizada WCAG 2.2 AA. Las pruebas realizadas cubren idioma, estructura de encabezados, nombres y referencias accesibles, foco, navegación por teclado, recursos y desbordamiento; no certifican conformidad completa.
- La comprobación de vista previa PlantUML y navegación desde enlaces SVG dentro de VS Code queda pendiente. Se detectaron VS Code 1.147.0, PlantUML 2.18.1 y Clickable SVG Viewer 0.0.2, pero el agente no pudo abrir el editor y verificar su perfil activo e interacción visual.
- No se publicó el sitio; la validación se limita a rutas HTTP locales.

## Entorno de verificación

Windows 10 x64, PowerShell 5.1.19041.6456; repositorio Git en revisión `2260dfa`.

| Grupo | Herramienta o capacidad | Necesidad | Versión y estado | Evidencia o límite |
| --- | --- | --- | --- | --- |
| General | Git | Requerida | 2.56.0 — operativo | La raíz y el estado del repositorio se consultaron correctamente. |
| General | PlantUML, Java y Graphviz | Requerida | PlantUML 1.2024.3, Java 21.0.1, Graphviz 2.44.1 — operativos | La muestra generó SVG y conservó su enlace relativo; se generaron y revisaron los seis SVG de esta iteración. |
| Proyecto | Node.js y Playwright CLI | Requerida | Node 24.22.3, CLI 0.1.25 — operativos | La muestra completó la interacción. Las páginas se probaron en Edge 158.0.4370.45 headless. |
| Proyecto | Servidor HTTP local | Requerida para esta validación | Python 3.10.4 — operativo | Se sirvió `docs/` por loopback para los recorridos y las solicitudes locales. |
| Proyecto | Firefox y WebKit de Playwright | Condicionada a disponibilidad | Runtime Firefox ausente de la caché; runtime WebKit ausente — no ejecutados | No se descargaron navegadores. Firefox del sistema no sustituye el runtime de Playwright verificado aquí. |
| Editor | Vista previa PlantUML y navegación en SVG | Recomendada | Extensiones detectadas; prueba — pendiente | No se pudo verificar desde la interfaz del editor ni confirmar el perfil activo. |

