# Informe de validación: Portada bilingüe de Sencif

## Resultado

Revisión del **29 de noviembre de 2026**: los siete criterios de éxito del plan se cumplen en los escenarios locales comprobados. Se utilizó Playwright CLI 0.1.25 con Microsoft Edge 158.0.4370.45, bajo el prefijo `/docs/` y desde una raíz HTTP que sirve directamente `docs/`. Los [resultados de navegador](artifacts/browser-validation.json) registran 22 comprobaciones de dimensiones, los recorridos de idioma y teclado y las pruebas sin JavaScript. No se registraron errores ni advertencias de consola ni solicitudes fallidas durante la comprobación de las portadas.

Se reutilizaron el plan aprobado, las tareas y el mapa existentes. La aprobación efectiva se obtuvo de `current.conf` (`first-work-plan=true`, `approved-plan=true`); se conservó el texto del plan conforme al procedimiento normativo, incluida su nota histórica de revisión inicial.

## Criterios de éxito

1. **Portadas, idiomas y equivalencia — Cumplido.** La portada inglesa se carga en /docs/ con lang=en y la española en /docs/es/ con lang=es. Ambas declaran doctype HTML, títulos y metadatos descriptivos, alternates hreflang y enlaces a su versión equivalente. Los snapshots muestran las mismas secciones y el mismo significado en las dos lenguas.
2. **Qué es Sencif, público y principios — Cumplido.** Las dos páginas presentan el framework, a los equipos de desarrollo como público y sus principios de sencillez, dirección humana, iteración, validación y trazabilidad. La formulación se contrastó con REQ-001 y la intención.
3. **Selector de idioma y navegación — Cumplido.** El selector identifica la lengua activa y aparece en escritorio y móvil. Se comprobó el cambio en las dos direcciones y en ambos tamaños, conservando `#principles`. En ambos idiomas, Tab alcanza el salto al contenido y el menú; Enter activa el salto a `#main` y Espacio abre el menú nativo. Sin JavaScript también se puede abrir el menú y cambiar de idioma mediante el enlace HTML, sin conservar el fragmento.
4. **Diseño adaptable — Cumplido.** En ambos idiomas se midieron 320, 390, 640, 720, 768, 940, 941, 1024, 1120, 1121 y 1440 px, incluyendo los límites de los cambios de composición. En las 22 combinaciones `scrollWidth` coincide con `clientWidth` y los rótulos del ciclo quedan dentro de sus fases. Las cuatro capturas actualizadas se compararon con las referencias aprobadas, revisando jerarquía, navegación, colores y distribución de escritorio y móvil. Se ajustaron el título y el espaciado de escritorio para aproximar la composición a la referencia; la comparación no es una prueba de identidad píxel a píxel.
5. **Guía transversal del ciclo — Cumplido.** `project-definition.md` está fuera de las cuatro fases y se conecta con todas mediante líneas continuas. El retorno desde validación a intención utiliza una línea discontinua y su explicación textual. En móvil, la guía discurre por la izquierda y el retorno por la derecha, sin compartir conexiones. Los elementos decorativos están ocultos a las tecnologías de asistencia; el significado también se expresa mediante texto.
6. **Secciones pendientes y destinos — Cumplido.** Las cinco secciones futuras están marcadas como próximas y no son enlaces. En cada página la comprobación del navegador encontró cero enlaces con fragmento sin destino. Las rutas HTTP locales de las dos páginas y cuatro recursos devuelven 200.
7. **Acceso al repositorio — Cumplido.** La navegación, el bloque principal y el pie conservan el enlace a GitHub e indican en inglés y español que el repositorio es privado y el acceso está restringido.

## Comprobaciones y evidencias

- Playwright comprobó `lang`, doctype, títulos, descripciones, `hreflang`, idioma activo, identificadores únicos y ausencia de fragmentos sin destino en ambas portadas.
- Las dos páginas y sus cuatro recursos compartidos devolvieron HTTP 200 mediante solicitudes GET. Se comprobó además la carga del logotipo y el cambio de idioma desde `/` y `/es/` en el servidor cuya raíz es `docs/`.
- Se comprobaron las 22 combinaciones de idioma y anchura, cuatro recorridos de cambio de idioma con fragmento y dos recorridos de teclado. Con un contexto real `javaScriptEnabled=false`, se verificaron el contenido esencial, el despliegue del menú y el cambio de idioma en las dos lenguas.
- El contraste calculado entre el blanco y el azul de los botones es 5,51:1; entre el azul de texto y el fondo claro comprobado, 4,91:1. El foco alcanza 5,51:1 sobre blanco y 9,97:1 sobre el azul noche. Estas comprobaciones puntuales no certifican conformidad WCAG completa.
- Los archivos publicados de logotipo y favicon coinciden byte a byte con los recursos de marca aprobados.
- Las capturas se guardan en [escritorio inglés](artifacts/landing-desktop.png), [móvil inglés](artifacts/landing-mobile.png), [escritorio español](artifacts/landing-desktop-es.png) y [móvil español](artifacts/landing-mobile-es.png).
- PlantUML 1.2024.3 regeneró los seis SVG a partir de sus fuentes actuales. Se analizaron como XML con raíz SVG, sin mensajes de error, y se verificó que conservan los enlaces relativos a archivos existentes. Los diagramas corresponden a [T-001](artifacts/T-001-components.svg), [T-002](artifacts/T-002-components.svg) y [T-003](artifacts/T-003-components.svg), con sus diagramas de secuencia asociados.
- Se comprobaron los enlaces locales y las anclas del plan, las tareas, este informe y el mapa acumulado. Las referencias de casos de uso apuntan directamente a las anclas estables del plan; las asociaciones del mapa se ajustaron a las del plan y las tareas, conservando los identificadores.

## Incidencias detectadas y corregidas

- Faltaban las conexiones gráficas de la guía transversal y el retorno del ciclo. Se añadieron mediante CSS compartido y un elemento decorativo en ambos HTML.
- La primera ejecución de la revisión detectó un rótulo fuera de su fase en español a 768 px. Se ajustaron el espaciado y la tipografía del ciclo entre 721 y 940 px; la ejecución posterior superó las 22 combinaciones.
- La ejecución restringida de Playwright no podía escribir el registro de su sesión en AppData; la de PlantUML no podía sobrescribir los SVG en `.agents`. Las operaciones se completaron mediante la autorización de ejecución correspondiente y se verificaron sus resultados. No hubo instalaciones ni cambios permanentes del entorno.

## Pruebas no ejecutadas y límites

- Firefox y WebKit no se ejecutaron: los ejecutables esperados por la instalación local de Playwright no existen en su caché. La validación de navegador se limita a Microsoft Edge basado en Chromium.
- No se ejecutó una auditoría automatizada WCAG 2.2 AA. Se revisaron manualmente la semántica visible, los textos alternativos, el foco y la navegación por teclado; esto no equivale a certificar conformidad completa.
- No se publicó el sitio ni se verificó la disponibilidad de la URL pública prevista. La validación fue local; el enlace de GitHub y el aviso de restricción se verificaron en el HTML y en los snapshots, sin iniciar una sesión en el repositorio privado.
- No hay una suite de regresión versionada. La revisión volvió a ejecutar los escenarios de las dos portadas ya existentes como regresión de los cambios de HTML y CSS.
- En la validación anterior quedaron registradas dos expresiones auxiliares de `eval` fallidas por el paso de comillas entre PowerShell y la CLI; no se consideraron superadas. La revisión actual ejecutó las comprobaciones desde un archivo de código de Playwright y verificó los escenarios descritos. Una consulta auxiliar de detección de navegadores tuvo el mismo problema de comillas y se sustituyó por un archivo ejecutable local, que confirmó la ausencia de Firefox y WebKit.

## Entorno de verificación

El agente es Codex y la ejecución se realizó en Windows 10 x64 con PowerShell 5.1. Se reutilizaron las instalaciones locales.

| Grupo | Herramienta o capacidad | Necesidad | Versión y destino | Estado | Evidencia o límite |
| --- | --- | --- | --- | --- | --- |
| General | Git | Requerida | 2.56.0.windows.2, copia local | operational | Repositorio y estado accesibles. |
| General | PlantUML y Java | Requerida | 1.2024.3 y Java 21.0.1, Windows | operational | Muestra funcional y seis SVG generados; XML y enlaces comprobados. Graphviz 2.44.1 lo proporciona el método existente. |
| Proyecto | Servidor HTTP | Requerida para esta validación | Python 3.10.4, loopback 3572 y 3573 | operational | Respuestas HTTP desde el prefijo y desde la raíz `docs/`. Se utilizó `py -3`, ya que `python` apunta a otra versión. |
| Proyecto | Playwright CLI y Edge | Requerida | CLI 0.1.25, Node 24.22.3, Edge 158.0.4370.45 | operational | La muestra `browser-check.html` devolvió `Result: environment-ok` tras introducir texto y pulsar el botón. Después se ejecutaron las pruebas de las portadas. |
| Proyecto | Firefox y WebKit | Condicionada a disponibilidad | Caché local de Playwright | missing | Binarios ausentes; no se descargaron. |
| Editor | Previsualización PlantUML y navegación SVG | Recomendada | VS Code 1.147.0; extensiones PlantUML 2.18.1 y Clickable SVG Viewer 0.0.2 detectadas | pending verification | No se comprobó su habilitación ni la interacción visual dentro del editor. La generación y los enlaces se validaron fuera de él. |

La muestra de diagnóstico del navegador solicitó un favicon inexistente y produjo un 404; esto no afectó a su interacción funcional. Los recorridos de las portadas, que sí declaran su favicon, terminaron sin errores. No se incorporaron dependencias de ejecución a `docs/`, ni se publicó el sitio.
