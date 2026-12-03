# Validación: Identidad y seguimiento en buscadores

## Resultado vigente: 2026-12-03

**Incremento técnico conforme; validación externa parcial.** T-001, T-002, T-003 y T-005 completadas; T-004 sigue parcial. El responsable comunica que ambos servicios están configurados y aporta [capturas resumidas](artifacts/2026-12-03-paneles.md). El [registro fechado](artifacts/2026-12-03-seguimiento.json) conserva estos datos sin sobrescribir el registro inicial. Los resultados externos pendientes se conservan como seguimiento, sin mantener una sesión activa esperando su procesamiento ni declarar todos los criterios superados.

| Criterio | Resultado actualizado y límite |
|---|---|
| 1–2. Identidad y equivalencia | Se conserva la revisión anterior. No se modifican las páginas ni sus recursos en esta continuación. |
| 3. Regresión y contraste | SEO local correcto; 14/14 pruebas unitarias. [Contraste HTTPS](artifacts/2026-12-03-public-validation.json): **18/18 archivos HTTP 200 y coincidentes con los locales**, incluido el archivo Google; doce páginas y sitemap válidos. La diferencia pública anterior ya no se observa. No se repiten los escenarios de navegador porque no cambia la interfaz. |
| 4. Propiedad, sitemap e indexación | Acceso a ambos paneles observado en capturas; rol exacto y método no consultados. Bing: sitemap «Correcto», doce URLs descubiertas, cero errores/advertencias. Google: envío aceptado, informe con fallo de lectura, pero prueba en tiempo real del XML satisfactoria a las 13:33 del 3 dic 2026. Causa inicial desconocida; lectura correcta posterior pendiente. Ambas portadas indexadas en Google; diez páginas Google y todas las de Bing pendientes de estado individual. |
| 5. Medición inicial | Hay evidencia parcial de indexación y sitemap. Se consultó rendimiento mediante capturas: Google indica procesamiento pendiente con ventana de 3 meses y búsqueda Web; Bing pide 48 horas. No existen métricas disponibles: impresiones, clics, CTR y posición media siguen desconocidos. El cero de páginas descubiertas en el sitemap de Google es un valor mostrado para ese informe con error, no un total del índice. |
| 6. Comparación | Procedimiento disponible; sin períodos ni filtros observados para comparar. |
| 7. Fidelidad | Preparación, publicación, acceso a panel, aceptación de envío, lectura e indexación separados. No se atribuye el fallo a una causa no demostrada ni se inventan métricas. |

T-005 corrige la clasificación del archivo de verificación existente sin modificar sus bytes: `load_pages()` valida nombre y contenido exactos en la raíz y lo separa de las páginas editoriales; el sitemap conserva doce canónicas. Un archivo candidato alterado bloquea la validación y la regeneración. Las tres nuevas pruebas cubren conservación del archivo, generación segura ante alteraciones y comprobación ordinaria de nombres parecidos/subdirectorios. `py -3 tests/seo.py` y `py -3 -m unittest discover -s tests -p "test_*.py" -v` se ejecutaron con **Python 3.10.4**, sin instalaciones.

El contraste público completo y las [tres solicitudes específicas al sitemap](artifacts/2026-12-03-sitemap-agents.json) requirieron acceso de red fuera del entorno restringido. Estas últimas devuelven HTTP 200 y doce URLs con cabeceras genérica, Googlebot y Bingbot; no emulan el origen de un rastreador real. La consulta pública del XML mediante la herramienta de navegación falló; el resultado HTTPS se obtuvo con el comprobador Python. La prueba en vivo real se acredita por la captura del responsable, no por las cabeceras simuladas.

El navegador y la alternativa de la skill `computer-use` no pudieron conectarse al escritorio (canal nativo no disponible). No se automatizan cuentas; el responsable aporta las pantallas. Los originales permanecen en la conversación: el repositorio conserva su transcripción y esta limitación de revisión independiente. El [archivo de verificación Google](../../../docs/googlea8ff73be916657da.html) ya existía; su presencia no demuestra por sí sola el método o rol de la cuenta.

PlantUML **1.2024.3**, disponible en la extensión del editor, generó ambos SVG de T-005; XML válido, sin mensajes de error y 24 enlaces relativos a fuentes existentes. No se utiliza la instalación 1.2026.10 del registro histórico, ausente de su antigua ruta en esta sesión. Se revisan los once identificadores y sus anclas y se actualiza el [mapa acumulado](../code-map.md). No se modifica `approved-plan`, la definición ni la intención; no se realiza ninguna publicación.

La revisión final comprobó **1145 enlaces** Markdown, PlantUML y SVG de la documentación revisada, sin destinos o anclas rotos; cuatro raíces SVG válidas de T-003/T-005; doce URLs por buscador en el registro, coherentes con el sitemap; dieciocho respuestas públicas satisfactorias y ausencia de errores en `git diff --check`. Se corrigieron y regeneraron los diagramas de T-003 que aún describían el intento inicial fallido de Python, para reflejar las once pruebas finalmente ejecutadas y ya documentadas en su informe histórico. Las nuevas pruebas y el contraste de esta continuación se representan en T-005.

**Continuación:** revisar si Google registra lectura correcta tras sus reintentos, obtener las inspecciones restantes y volver a consultar rendimiento de ambos servicios con fecha, período y filtros cuando se procese. Google solicita volver mañana; Bing, dentro de 48 horas. Son mensajes de los proveedores, no garantías de disponibilidad. La [ayuda oficial de Google](https://support.google.com/webmasters/answer/7451001?hl=en) explica los reintentos y la inspección en vivo del sitemap. No hay un defecto demostrado que justifique cambiar el XML actual.

## Resultado histórico: 2026-12-02

**Iteración 9 parcialmente validada el 2026-12-02.** T-001, T-002 y T-003 completadas: identidad precisada en doce páginas, [procedimiento personal de Google y Bing](seguimiento-en-buscadores.md) preparado con [registro inicial](artifacts/medicion-inicial.json), y comprobaciones locales y contraste público ejecutados. T-004 depende de la configuración externa y de los datos.

El responsable confirma que ambos servicios todavía no están configurados y solicita preparar su configuración posterior. No hay propiedades verificadas, permisos confirmados, envíos de sitemap ni informes externos obtenidos por esta iteración. Las métricas se conservan como `null`; las listas vacías significan que no se han incorporado observaciones, no que un buscador haya devuelto cero resultados.

No se han publicado estos cambios. Los diecisiete archivos públicos consultados responden HTTP 200; **las doce páginas públicas difieren del incremento local**, mientras que sitemap y cuatro recursos coinciden. El contraste no acredita que el nuevo contenido esté publicado.

Cobertura: [REQ-010](../../project-definition.md#req-010), [REQ-011](../../project-definition.md#req-011), [REQ-007](../../project-definition.md#req-007), [REQ-008](../../project-definition.md#req-008). Los once requisitos tienen identificadores únicos y anclas explícitas coherentes inmediatamente antes de sus encabezados; existen todos los requisitos de la intención. Modo continuo; se preservan la definición, la intención y la configuración previas del usuario, incluido `approved-plan`.

## Criterios de éxito

| Criterio | Evidencia y límite | Resultado |
|---|---|---|
| 1. Identidad coherente y equivalencia bilingüe | Revisión de seis parejas; títulos, descripciones e introducciones precisados; H1 de skills y ejemplos identifica Sencif. [Inventario](artifacts/source-review.json). | Cumplido localmente; cambio sin publicar |
| 2. Identidad fiel y marcado aplicable | Sin Sensif/Sensify en los HTML como alias o afiliaciones; sin marcado estructurado nuevo. Recursos oficiales accesibles y descripción acorde con el framework. | Cumplido localmente |
| 3. Regresión y contraste público | 96 escenarios Edge correctos; `seo.py` y once pruebas unitarias correctas. `public_seo.py` recibió 17/17 respuestas HTTP 200 y registró doce diferencias HTML; sitemap y cuatro recursos coinciden. [Resultado Python](artifacts/public-validation-python.json). | Comprobaciones ejecutadas; publicación distinta, por lo que la igualdad pública queda parcial |
| 4. Propiedad, sitemap e indexación | Guía contrastada con fuentes oficiales; prefijo, etiquetas auténticas, permisos, publicación y confirmación separados. Recorrido documental; ningún recorrido dentro de cuentas configuradas. | Preparado documentalmente; confirmación externa pendiente |
| 5. Medición inicial | Registro con doce URL por buscador, fases, períodos, filtros y métricas desconocidas. Sin exportaciones ni inspecciones del índice disponibles. | Pendiente; no se ha obtenido una medición externa |
| 6. Repetición y comparación | Pasos de extracción, conservación, segmentación, períodos absolutos equivalentes y límites de agregación documentados. Sin dos períodos observados. | Procedimiento preparado; comparación real pendiente |
| 7. Validación fiel | Informe que separa preparación, publicación, confirmación externa, indexación y rendimiento; ausencia distinta de cero y limitaciones explícitas. | Cumplido como informe de validación parcial |

## Revisión semántica y visual

| Pareja | Tema y equivalencia comprobados |
|---|---|
| [Portada EN](../../../docs/index.html) / [ES](../../../docs/es/index.html) | Nombre del framework, software con agentes de IA, intenciones, dirección humana y trazabilidad documental. H1 de la referencia visual conservado. |
| [Flujo EN](../../../docs/how-it-works.html) / [ES](../../../docs/es/como-funciona.html) | Identidad aplicada al ciclo, decisiones humanas y evidencia documental. Se conservan ambos modos de ejecución y límites de compatibilidad. |
| [Estructura EN](../../../docs/structure.html) / [ES](../../../docs/es/estructura.html) | Identidad aplicada a requisitos, planes, tareas, validación y código enlazados. Referencias históricas conservadas. |
| [Skills EN](../../../docs/skills.html) / [ES](../../../docs/es/skills.html) | Nombre en H1 y cinco ayudas opcionales para agentes y trazabilidad, sin ampliar sus capacidades. |
| [Instalación EN](../../../docs/installation.html) / [ES](../../../docs/es/instalacion.html) | Identidad aplicada a incorporación, conservación de Git y primera intención. Instrucciones y descargas existentes conservadas. |
| [Ejemplos EN](../../../docs/examples.html) / [ES](../../../docs/es/ejemplos.html) | Nombre en H1 y contexto del framework; se mantiene la distinción entre traza real y ejemplo ilustrativo. |

Se consultaron los mockups aprobados. Las capturas españolas a [390 px](artifacts/seo-home-es-390.png) y [1440 px](artifacts/seo-home-es-1440.png) mantienen cabecera, selector, jerarquía, tarjetas y conexiones legibles, sin desbordamiento en los escenarios probados. CSS, recursos de marca y comportamiento del selector no se modifican.

## Comprobaciones ejecutadas

- **Fuentes:** revisión con Node.js de doce títulos/descripciones únicos y ausencia de denominaciones ajenas. Al eliminar únicamente los campos editoriales previstos (título, descripción, introducción y texto del H1), cada HTML coincide con su versión de `HEAD`; se conservan atributos, canónicas, alternas, enlaces y estructura. [Resultado y huellas](artifacts/source-review.json). No equivale a ejecutar `seo.py`.
- **Comprobadores locales Python:** `py -3 tests/seo.py` — correcto: 12 páginas; metadatos, enlaces, idiomas, canónicas y sitemap coherentes. `py -3 -m unittest discover -s tests -p "test_*.py" -v` — **11/11 pruebas correctas** con Python 3.14.10. La ejecución requirió permisos ampliados para crear directorios temporales; no se modificó el código de comprobación.
- **Navegador:** `playwright-cli -s=sencif-iteration-9 run-code --filename tests/browser-seo.js --raw`, con Edge **158.0.4370.45** y ocho contextos aislados: raíz y `/sencif-web/` × JavaScript activado/desactivado × 390/1440 px. **96/96 escenarios correctos**, cero errores de carga/consola o desbordamiento; selector bidireccional, menú por teclado, navegación española y sitemap. [Resultado y huella del script](artifacts/browser-results.json). [browser-seo.js](../../../tests/browser-seo.js) no se modifica.
- **HTTPS:** GET anónimo mediante Node.js de doce HTML, sitemap y cuatro recursos: **17/17 HTTP 200**, URL finales propias y tipos correctos. Doce canónicas y alternas recíprocas coherentes; sin restricciones HTML ni cabeceras `X-Robots-Tag` o `Link` observadas. Sitemap y recursos coinciden al normalizar CRLF en texto; doce HTML difieren por el contenido sin publicar. [Cabeceras, huellas y diferencias](artifacts/public-validation.json).
- **Comprobador HTTPS Python:** `py -3 tests/public_seo.py --output .agents/iterations/iteration-9/artifacts/public-validation-python.json` consultó los mismos 17 archivos: **17/17 HTTP 200**. Registró las doce páginas HTML como diferentes del incremento local; sitemap y cuatro recursos coinciden. El proceso devuelve estado no satisfactorio por esas diferencias, que se conservan en el informe y no se presentan como una publicación actualizada.
- **Robots:** el archivo del origen `https://sencif.github.io/robots.txt` responde **404** para agente genérico y cadenas `Googlebot` y `Bingbot`; no se suministran reglas, conforme al [RFC 9309, sección 2.3.1.3](https://www.rfc-editor.org/rfc/rfc9309.html#section-2.3.1.3). No se emulan decisiones de rastreadores reales ni se añade un robots en el subdirectorio.
- **Recursos oficiales:** repositorios del framework y de la web e historial de releases responden HTTP 200; respuestas en la evidencia pública. La descripción concuerda con la [presentación oficial del framework](https://github.com/Sencif/Sencif). No se vuelven a descargar paquetes ni se revalidan todas las referencias externas de las guías.
- **Seguimiento:** registro JSON parseado y contrastado con las doce canónicas del sitemap para cada buscador, seis URL por idioma; métricas desconocidas. Correspondencia revisada entre campos, pasos personales y evidencias requeridas. No se ejecutan altas, autorizaciones entre cuentas o envíos.
- **Diagramas y trazabilidad:** PlantUML **1.2026.10** generó seis SVG de T-001 a T-003 y la muestra del entorno. XML válido, sin errores y con enlaces relativos existentes. T-003 documenta las comprobaciones ejecutadas y la diferencia pública pendiente de publicación. [Mapa acumulado](../code-map.md) actualizado bajo los cuatro requisitos, preservando trazas anteriores; enlaces Markdown, anclas y fuentes de diagramas revisados.

## Entorno comprobado mediante la skill environment

| Grupo | Herramienta o capacidad | Necesidad | Versión y destino | Estado y evidencia |
|---|---|---|---|---|
| General | Git | Requerida | 2.35.1.windows.2, Windows 10.0.19045 x64 | Operativo: estado, diferencias y lectura de `HEAD`. |
| General | PlantUML, Java y Graphviz | Requerida | PlantUML 1.2026.10 en AppData/Local/Programs/PlantUML; Java 17 y Graphviz 2.44.1 | Operativos: [muestra](artifacts/plantuml-check.puml), [SVG](artifacts/plantuml-check.svg), Source/Result y enlace relativo conservados; seis SVG de tareas. |
| Proyecto | Python para comprobadores existentes | Requerida para T-003 | Python 3.14.10 mediante `py -3`; invocación directa `python.exe` sin acceso | Operativo mediante el lanzador; suite y comprobador local ejecutados. La suite necesitó permisos ampliados para directorios temporales. |
| Proyecto | Node.js | Requerida para la alternativa de esta sesión | 26.13.1 | Operativo: servidor temporal loopback, revisión acotada y GET HTTPS. Sin dependencias nuevas de la web. |
| Proyecto | Playwright CLI y Edge | Requerida | CLI 0.1.25; Edge 158.0.4370.45 | Operativos: muestra de entorno con entrada y clic mostró `Result: environment-ok`; después, 96 escenarios. |
| Proyecto | Firefox y WebKit | Verificación de compatibilidad prevista | Sin motor ejecutado en esta sesión | No ejecutados. |
| Editor | Vista PlantUML y navegación interactiva SVG | Recomendada | VS Code 1.148.0; visor SVG detectado | Pendiente prueba interactiva del editor. Validez y enlaces comprobados en archivos. |

Las versiones se comprobaron directamente. Playwright necesitó permisos para escribir su sesión aislada en AppData. La muestra produjo un 404 de favicon ajeno al sitio; la regresión del sitio tuvo cero errores. No se instalan herramientas ni se alteran permisos del equipo. El servidor temporal y la sesión aislada se cierran al terminar.

La revisión final detectó caracteres dañados al transmitir texto desde PowerShell a Node.js. Se corrigieron los archivos afectados usando Unicode explícito, se regeneró el SVG afectado y se repitieron los 96 escenarios con los textos definitivos, sin errores. La [revisión de fuentes](artifacts/source-review.json) comprueba también la codificación de los campos editoriales; las huellas de ambas evidencias corresponden a los archivos finales. Se verificaron **1002 enlaces** Markdown, PlantUML y SVG con sus anclas, sin errores, y las siete raíces XML SVG. [Resumen final](artifacts/final-checks.json), [muestra de navegador](artifacts/environment-browser.yml).

## No ejecutado y continuación al 2026-12-02 (histórico)

1. **T-004, Google:** obtener la etiqueta auténtica para el prefijo, incorporarla, autorizar su publicación, confirmar la propiedad, comunicar el sitemap e inspeccionar las doce canónicas. Conservar los informes disponibles siguiendo el procedimiento.
2. **T-004, Bing:** comprobar alcance y método aceptados, incorporar una señal auténtica si procede, publicarla con autorización, confirmar, comunicar el sitemap e inspeccionar URL. Si exige una raíz o permiso no disponible, conservar la limitación sin atribuir control del origen.
3. **Datos externos:** indexación y rendimiento desconocidos; comparación temporal pendiente de períodos suficientes. Registrar retrasos y límites observados al configurar cada servicio. No se usan búsquedas manuales como prueba de indexación.
4. **Publicación y calidad:** no se actualizó GitHub Pages ni se crearon commits. Publicar el incremento o las señales requiere autorización expresa según el proyecto. Auditoría integral WCAG y compatibilidad Firefox/WebKit no ejecutadas.

No se añade marcado `WebSite`: Google [no admite su función de nombre de sitio en subdirectorios](https://developers.google.com/search/docs/appearance/site-names?hl=en). No se prometen indexación inmediata, posición concreta ni aumentos garantizados de tráfico. Las fuentes oficiales de verificación, inspección, rendimiento y comparación se enlazan junto a cada paso del procedimiento.

## Participación de agentes de IA

| Agente | Proveedor | Modelo | Actividades | Fecha |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 | Lectura normativa, comprobación de requisitos, intención y mapa; contraste de fuentes; planificación y revisión; diagnóstico funcional de herramientas y sesiones; consulta de fuentes oficiales; edición bilingüe de doce HTML; procedimiento y registro inicial; 96 escenarios Edge; `seo.py` y 11/11 pruebas unitarias; contraste HTTPS Python de 17 archivos con 12 diferencias HTML registradas; revisión de fuentes y recursos oficiales; generación y comprobación de PlantUML/SVG; actualización de tareas, validación y mapa; revisión de enlaces y evidencias | 2026-12-02 |
| Codex | OpenAI | GPT-6 | Revisión de configuración comunicada y capturas; consulta de fuentes oficiales; diagnóstico de acceso al escritorio y del comprobador; planificación e implementación de T-005; SEO local y 14/14 pruebas; contraste público de 18 archivos y tres solicitudes al sitemap; transcripción de paneles y registro fechado; diagramas y SVG; actualización de procedimiento, tareas, validación y mapa y revisión de enlaces | 2026-12-03 |
