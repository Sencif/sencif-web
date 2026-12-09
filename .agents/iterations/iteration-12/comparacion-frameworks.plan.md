# Plan de trabajo — Comparación de frameworks

## Referencias y alcance

La intención [Comparación de frameworks de desarrollo con agentes de IA](../../intention-catalog/comparacion-frameworks/comparacion-frameworks.md) desarrolla [REQ-013](../../project-definition.md#req-013) y contribuye a la equivalencia bilingüe de [REQ-007](../../project-definition.md#req-007) y al acceso mediante la navegación de [REQ-008](../../project-definition.md#req-008).

La sección incorporará una comparación descriptiva y actualizable de Sencif y los seis frameworks externos indicados en el material preliminar de la intención. Antes de mostrar una versión, fuente, afirmación o valoración se verificará su correspondencia con documentación oficial de la referencia evaluada. La matriz distinguirá hechos documentados, resultados parciales u opcionales, evidencia insuficiente y resultados empíricos; no convertirá la ausencia de evidencia en una afirmación de ausencia ni calculará puntuaciones o posiciones globales.

El incremento comprende las páginas equivalentes en inglés y español, su acceso desde la navegación principal, una matriz consultable sin JavaScript, los filtros de frameworks, categorías y diferencias y la consulta cómoda de todas sus columnas durante el recorrido vertical. Se reutilizarán la cabecera y navegación existentes, [site.css](../../../docs/assets/site.css), [language-switcher.js](../../../docs/assets/language-switcher.js) y la infraestructura de comprobación SEO y vista previa en [seo.py](../../../tests/seo.py), [test_seo.py](../../../tests/test_seo.py) y [preview.py](../../../tests/preview.py).

El [mapa acumulado](../code-map.md) ya relaciona esta iteración con [comparison.html](../../../docs/comparison.html), [es/comparacion.html](../../../docs/es/comparacion.html), [comparison.css](../../../docs/assets/comparison.css), [comparison.js](../../../docs/assets/comparison.js), [browser-comparison.js](../../../tests/browser-comparison.js) y el helper de autoría [render_comparison.py](../../../tools/render_comparison.py). La revisión selectiva del código confirma que existen la tabla estática, los filtros por códigos de resultado y la primera columna con posicionamiento fijo durante el desplazamiento horizontal. También confirma que la matriz sigue dentro de `.shell`, que limita su ancho, que los encabezados de frameworks no tienen retención vertical y que la región usa `overflow: auto` sin una altura limitada al espacio visible. Las pruebas actuales recorren anchuras y filtros, pero no comprueban el recorrido combinado por todas las zonas de la matriz ni la interacción táctil. Estos hallazgos orientan el trabajo pendiente; los estados y resultados existentes no acreditan los criterios ampliados de la intención.

Conservar los siete frameworks, sus versiones o commits, criterios, resultados, fuentes y traducciones existentes. Las mejoras de presentación no requieren cambiar la investigación ni reducir el contenido. Reutilizar los datos de autoría de `artifacts/comparison-data.json` y mantener las páginas coherentes con el helper si cambia el marcado generado, sin convertirlo en un requisito de ejecución o publicación de la web. Los [mockups de escritorio](../../resources/landing-desktop.png) y [móvil](../../resources/landing-mobile.png), consultados durante esta revisión, orientan la marca, los colores, la tipografía, los márgenes y la navegación; la matriz tendrá el ancho específico que exige la intención.

## Casos de uso

<a id="uc-001"></a>
### UC-001 — Consultar una comparación documentada y bilingüe

**Requisitos:** [REQ-013](../../project-definition.md#req-013), [REQ-007](../../project-definition.md#req-007).

La persona visitante abre la sección en inglés o español, consulta la misma selección de frameworks y criterios, identifica las versiones y fechas de revisión y puede seguir las fuentes oficiales de las afirmaciones. La página comunica el alcance de cada criterio, separa hechos y valoraciones y declara incertidumbre y limitaciones donde la evidencia no baste. El contenido comparativo esencial se encuentra en el HTML y sigue disponible sin ejecutar JavaScript.

<a id="uc-002"></a>
### UC-002 — Explorar la matriz mediante filtros

**Requisitos:** [REQ-013](../../project-definition.md#req-013).

La persona visitante selecciona frameworks y categorías y restablece los filtros al estado inicial con todas las opciones seleccionadas y el filtro de diferencias desactivado. Con cero frameworks se muestra una indicación para seleccionar al menos uno; con uno se muestran sus criterios y se deshabilita el filtro de diferencias. Con dos o más, dicho filtro oculta criterios cuyo resultado descriptivo coincide, aunque difieran los textos explicativos.

<a id="uc-003"></a>
### UC-003 — Llegar a la comparación y cambiar de idioma

**Requisitos:** [REQ-013](../../project-definition.md#req-013), [REQ-008](../../project-definition.md#req-008), [REQ-007](../../project-definition.md#req-007).

La persona visitante llega a la comparación desde la navegación principal en escritorio o móvil, y puede abrir su página equivalente en el otro idioma mediante el selector visible y accesible.

<a id="uc-004"></a>
### UC-004 — Recorrer una matriz amplia sin perder las referencias

**Requisitos:** [REQ-013](../../project-definition.md#req-013), [REQ-007](../../project-definition.md#req-007).

La persona visitante consulta la matriz en escritorio, tableta o móvil aprovechando el ancho disponible y manteniendo márgenes y texto legible. Durante el desplazamiento vertical conserva visibles los nombres y versiones o commits de los frameworks; durante el horizontal conserva la identificación del criterio. Puede desplazarse horizontalmente desde las zonas inicial, intermedia y final, sin bajar al final de la matriz para encontrar el mecanismo, y consultar íntegramente la primera, las intermedias y la última columna. Los encabezados, la columna de criterios y los controles no impiden acceder al contenido. El comportamiento se conserva al aplicar filtros y restablecerlos, con operación por teclado y mediante interacción táctil donde corresponda, en ambos idiomas.

## Tareas

### T-001 — Verificar referencias, criterios y evidencia de la matriz

**Casos de uso:** [UC-001](#uc-001).
**Requisitos:** [REQ-013](../../project-definition.md#req-013).

Verificar las siete referencias de versión o commit y revisar las afirmaciones del material preliminar frente a fuentes oficiales correspondientes a cada referencia. Definir los resultados descriptivos y el alcance de los criterios, registrar fechas y referencias estables, distinguir núcleo, extensiones y dependencias de configuración, y conservar explícitamente la incertidumbre cuando la evidencia sea insuficiente. Guardar la investigación en el artefacto versionado `artifacts/comparativa-frameworks-evidencias.md`, dentro de esta iteración, como registro reutilizable y fuente de referencia de la comparativa. Mantener una entrada por afirmación o celda revisada con framework y versión o commit, criterio, resultado descriptivo, justificación y limitaciones, URL oficial estable vinculada a esa versión y fecha de consulta; señalar allí la evidencia insuficiente y las valoraciones como tales. T-002 utilizará este registro para redactar ambas páginas. Las futuras actualizaciones ampliarán o revisarán sus entradas conservando la referencia y fecha de cada revisión, y el mismo registro permitirá seleccionar y resumir hallazgos con sus fuentes para una tabla posterior en el README de Sencif; esta tarea no modifica ese README.

### T-002 — Crear las páginas comparativas equivalentes

**Casos de uso:** [UC-001](#uc-001), [UC-003](#uc-003).
**Requisitos:** [REQ-013](../../project-definition.md#req-013), [REQ-007](../../project-definition.md#req-007), [REQ-008](../../project-definition.md#req-008).

Mantener las páginas estáticas inglesa y española con la matriz y metodología basadas en T-001, referencias por framework, fecha de revisión, descripciones accesibles, metadatos SEO y navegación compartida. Reutilizar el marcado y los datos existentes y mantener su organización para incorporar criterios y frameworks sin rehacer toda la sección. Verificar que la información principal se consulta sin JavaScript. Coordinar con T-005 cualquier ajuste de la región de tabla y del marcado generado por el helper.

### T-003 — Incorporar filtros accesibles para la matriz

**Casos de uso:** [UC-002](#uc-002).
**Requisitos:** [REQ-013](../../project-definition.md#req-013).

Mantener el comportamiento JavaScript para seleccionar frameworks y categorías, restablecer valores, gestionar los estados de cero o un framework y filtrar por diferencias de resultados descriptivos. El HTML conservará la matriz esencial; los controles tendrán etiquetas y estados accesibles y una presentación adaptable. Coordinar con T-005 los cambios de geometría provocados por los filtros, evitando encabezados o mecanismos de desplazamiento desincronizados, y conservar los mensajes de selección vacía y de un solo framework.

### T-004 — Integrar la navegación bilingüe y validar el incremento

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002), [UC-003](#uc-003), [UC-004](#uc-004).
**Requisitos:** [REQ-013](../../project-definition.md#req-013), [REQ-007](../../project-definition.md#req-007), [REQ-008](../../project-definition.md#req-008).

Conservar la integración de la sección en la navegación principal de ambos idiomas y comprobar sus rutas, enlaces alternos, selector de idioma, contenido equivalente, metadatos y filtros. Contrastar las celdas frente a las fuentes verificadas; ejecutar las comprobaciones SEO y de navegador pertinentes, incluidos los estados iniciales, reinicio, selección nula, individual y múltiple, y el filtro que compara resultados descriptivos. Antes de confiar en las comprobaciones de navegador, verificar Playwright CLI o su invocación local compatible mediante la skill `environment`, conforme a la definición del proyecto.

Ampliar [browser-comparison.js](../../../tests/browser-comparison.js) para validar T-005 en ambos idiomas con ventanas representativas de escritorio (1440 × 900 y 1920 × 1080), tableta (768 × 1024 y 1024 × 768) y móvil (390 × 844 y 320 × 568), registrando ancho y alto efectivos. Recorrer las zonas inicial, intermedia y final de la matriz y, en cada una, las posiciones horizontales inicial, intermedia y final. Comprobar la visibilidad de nombres y versiones, la asociación de cada celda con su criterio, el acceso a la primera y última columna y a las fuentes y la disponibilidad del desplazamiento sin llegar al final vertical. Ejercitar teclado, foco visible e interacción táctil emulada en tableta y móvil; una asignación programática de `scrollLeft` sirve para situar una captura, pero no sustituye la comprobación de la interacción.

Repetir los recorridos relevantes tras seleccionar uno o varios frameworks, cambiar categorías, activar diferencias y restablecer; comprobar por separado el estado sin frameworks. Revisar también el acceso a la tabla completa sin JavaScript. Obtener capturas de las resoluciones y posiciones comprobadas y abrirlas para inspección visual efectiva. Identificar cada captura revisada y registrar observaciones sobre legibilidad, superposiciones, márgenes y acceso al contenido. Combinar esa revisión con las comprobaciones de navegador; la mera generación de capturas, las dimensiones y la ausencia de desbordamiento de la página no bastan. Ejecutar las regresiones de navegación, idioma, SEO y cabecera que puedan verse afectadas y registrar el motor utilizado, fallos, limitaciones y verificaciones no ejecutadas.

### T-005 — Adaptar el ancho y el desplazamiento de la matriz

**Casos de uso:** [UC-004](#uc-004), [UC-002](#uc-002).
**Requisitos:** [REQ-013](../../project-definition.md#req-013), [REQ-007](../../project-definition.md#req-007).

Aplicar en [comparison.css](../../../docs/assets/comparison.css) un contenedor específico para la matriz que aproveche el ancho de la ventana respetando los márgenes, sin heredar el límite estrecho de `.shell` ni cambiar globalmente la composición de las demás páginas. Mantener anchuras de columna y tamaños de texto legibles; conservar todas las columnas y permitir el desplazamiento necesario en las resoluciones pequeñas.

Organizar la consulta en una región desplazable cuya altura se ajuste al espacio útil de la ventana, teniendo en cuenta la cabecera del sitio. Mantener los encabezados de frameworks visibles durante el recorrido vertical y la columna de criterios durante el horizontal; resolver su intersección, fondos y orden de apilamiento para que ninguna superposición impida consultar celdas, versiones o enlaces. Mantener el mecanismo horizontal accesible durante todo el recorrido vertical de la región, también en ventanas bajas. La primera y última columna deberán poder alcanzarse y leerse íntegramente.

Conservar una tabla semántica y una región identificada y operable con teclado, foco visible y desplazamiento táctil. Priorizar HTML y CSS nativos; si la coordinación del desplazamiento precisa JavaScript, limitar el ajuste a [comparison.js](../../../docs/assets/comparison.js), conservar la consulta esencial sin él y sincronizarlo con la selección de columnas y filas. Actualizar ambas páginas y el helper cuando sea necesario para mantener equivalencia. No resolver el espacio ocultando definitivamente contenido o reduciendo los datos, las fuentes, las versiones o los comportamientos existentes.

## Orden de ejecución y entregables

Retomar T-001 a T-003 sobre los artefactos existentes, implementando solo los ajustes necesarios; realizar T-005 antes de cerrar las comprobaciones de T-004. Conservar los identificadores, las evidencias previas y la trazabilidad, y revisar de nuevo los criterios ampliados aunque existan tareas marcadas. Una vez aprobado este plan, sincronizar el documento de tareas con T-005 y las comprobaciones ampliadas.

Cada tarea completada deberá contar con sus diagramas de componentes y secuencia `.puml` y `.svg` en `artifacts/`, con enlaces relativos al código y SVG generados y verificados con PlantUML. Al retomar la ejecución, actualizar los diagramas afectados y generar los correspondientes a T-005; completar el informe de validación con resultados por criterio y actualizar el mapa acumulado según `.agents/index.md`. Durante esta revisión previa a la aprobación solo se actualiza el plan.

## Criterios de éxito y comprobaciones

1. Las páginas inglesa y española son accesibles desde la navegación principal y mantienen equivalencia semántica. Se comprobarán rutas, navegación, alternates, selector e idioma activo en ambos sentidos.
2. Sencif y los seis frameworks externos muestran las versiones o commits confirmados, fecha de revisión y fuentes oficiales correspondientes. Se revisará cada afirmación y valoración frente a evidencia precisa y estable de esa referencia.
3. La matriz presenta criterios definidos, alcance y limitaciones; distingue hechos, valoraciones, evidencia insuficiente y resultados empíricos cuando proceda. No muestra puntuación ni clasificación global y no interpreta falta de evidencia como inexistencia.
4. Los filtros se inicializan con todos los frameworks y categorías seleccionados, con diferencias apagado; reiniciar restaura exactamente ese estado. Se prueban cero, uno y varios frameworks y las filas resultantes, incluyendo diferencias solo en texto explicativo.
5. El contenido esencial de la matriz está en el HTML y puede consultarse sin JavaScript. Se revisan accesibilidad, navegación por teclado, enlaces y presentación en los tamaños de pantalla pertinentes.
6. La organización permite agregar frameworks y criterios manteniendo identificables los datos, fechas, fuentes y resultados existentes.
7. La matriz aprovecha el ancho disponible en cada resolución, respetando los márgenes y evitando una limitación innecesaria a la columna estrecha de contenido. Se comprobará mediante el recorrido y la revisión visual de T-004, además de las mediciones de ventana y región (criterio 10 de la intención).
8. Los nombres y versiones o commits de los frameworks permanecen visibles durante el recorrido vertical de la matriz en las zonas inicial, intermedia y final (criterio 11 de la intención).
9. La columna de criterios permanece visible durante el recorrido horizontal, manteniendo la asociación con los resultados consultados (criterio 12 de la intención).
10. El mecanismo de desplazamiento horizontal está accesible en todas las zonas verticales sin tener que llegar al final; se comprueba su uso efectivo mediante teclado y la interacción táctil aplicable (criterio 13 de la intención).
11. Todas las columnas, incluidas la primera y la última, permiten consultar íntegramente nombres, versiones, criterios, resultados y fuentes; no hay recortes ni superposiciones que impidan su lectura o acceso en ninguna de las posiciones comprobadas (criterio 14 de la intención).
12. La matriz sigue siendo legible y utilizable en escritorio, tableta y móvil, en ambos idiomas, tras los cambios de filtros y su restablecimiento. Las capturas obtenidas se revisan visualmente y se relacionan con las observaciones y las interacciones comprobadas (criterio 15 de la intención).

Los puntos 1 a 6 cubren los criterios 1 a 9 de la intención: navegación y equivalencia (punto 1), versiones y evidencia (puntos 2 y 3), filtros y sus estados (punto 4), consulta sin JavaScript y accesibilidad (punto 5) y mantenibilidad (punto 6). Los puntos 7 a 12 cubren expresamente los criterios 10 a 15 mediante UC-004 y T-005, con comprobación en T-004.

La validación documentará cada resultado observado y distinguirá verificaciones locales de cualquier comprobación que dependa de la web publicada. Los datos preliminares del material de referencia no se considerarán evidencia hasta ser contrastados. No se declararán cumplidos los criterios de presentación si falta alguna comprobación necesaria o la revisión visual efectiva. La aprobación de este plan no autoriza una actualización pública del sitio.

## AI Agent Participation

| Agent | Provider | Model | Activities | Date |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 | Revisión de instrucciones, definición del proyecto, intención y mapa acumulado; comprobación de requisitos y planificación inicial de la iteración 12, incluido el destino y estructura reutilizable del registro de evidencias; revisión del plan aprobado, de sus nueve criterios de éxito y del código reutilizable antes de la ejecución. Nueva revisión con `approved-plan=false`: comprobación de los trece identificadores y anclas de requisitos y de las referencias de la intención; consulta de mockups y contraste selectivo del código; actualización del plan para cubrir los quince criterios de la intención mediante UC-004, T-005 y las comprobaciones ampliadas de T-004, sin ejecutar tareas ni validaciones del incremento. Revisión posterior con `approved-plan=true`: comprobación de cobertura de los quince criterios, requisitos y anclas, mapa acumulado y código pertinente; consulta de las dos referencias visuales y continuación de la ejecución autorizada sin cambios funcionales en el plan. | 2026-12-09 |
