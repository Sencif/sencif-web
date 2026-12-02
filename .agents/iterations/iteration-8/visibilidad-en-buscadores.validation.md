# Validación: Visibilidad en buscadores

## Resultado

**Iteración 8 completada el 2026-12-02, con validación local y pública del 2026-12-01.** T-001 a T-004 están completadas. Las doce páginas, el sitemap y los cuatro recursos responden HTTP 200 y coinciden con el incremento local. La copia descargada supera el comprobador SEO; no se observan restricciones HTTP de indexación ni reglas robots suministradas. Se acredita la preparación técnica descrita por la intención, sin afirmar indexación efectiva ni posición en resultados.

La definición global recoge la confirmación del responsable de `https://sencif.github.io/sencif-web/` como URL definitiva. Se conservaron las doce canónicas y sus alternas correctas, se precisaron las descripciones de las portadas, se repararon caracteres deteriorados de cuatro guías inglesas y se retiraron referencias actuales a un repositorio privado en las dos guías de estructura. El sitemap contiene las doce canónicas, sin rutas internas ni fechas inventadas. La web sigue siendo estática, sin nuevas dependencias de ejecución ni compilación.

## Criterios de éxito

| Criterio de la intención | Comprobaciones y evidencias | Resultado |
|---|---|---|
| 1. Metadatos y contenido descriptivo propios | Revisión de las seis parejas, títulos/descripciones distintos, un H1 descriptivo y jerarquía sin saltos. `seo.py` y recorrido de navegador. | Cumplido localmente |
| 2. Acceso mediante enlaces HTML, sin JavaScript | Grafo desde la portada, resolución de destinos y fragmentos de los doce HTML y de sus recursos. Menús de ambas portadas y selector en los 96 escenarios, incluidos contextos con JavaScript desactivado. | Cumplido localmente |
| 3. Equivalencia, idioma y versiones canónicas | Revisión semántica; `lang`, canónicas propias y alternas absolutas recíprocas `en`/`es`/`x-default`. Selector bidireccional y conservación de `#main` con JavaScript. | Cumplido localmente |
| 4. Sitemap válido, actualizado y público | XML con namespace del protocolo, doce `loc` únicas e igualdad exacta con las canónicas descubiertas. Las pruebas detectan altas, bajas, duplicados y XML roto. Servido HTTP 200 bajo ambas bases locales y en la URL pública; XML descargado coincidente con las doce canónicas. | Cumplido localmente y en público |
| 5. Ausencia de bloqueos involuntarios | No hay `noindex`, `nofollow` ni restricciones equivalentes en los HTML revisados; no existe `docs/robots.txt`. Los diecisiete HTTP 200 no incluyen `X-Robots-Tag` ni `Link`; el HTML descargado carece de bloqueos. Robots del origen responde 404 para agente genérico, Googlebot y Bingbot, sin reglas suministradas. | Cumplido localmente y en público |
| 6. Validación y regresión bajo ambas bases | Once pruebas de detección correctas y 96 escenarios Edge a 390/1440 px, raíz y `/sencif-web/`, con/sin JavaScript. Sitemap HTTP 200 en ocho contextos; cero errores de carga/consola o desbordamientos. | Cumplido localmente en Edge |
| 7. Validación del alojamiento ya publicado | GET HTTPS sin credenciales a doce páginas, sitemap y cuatro recursos: 17/17 HTTP 200, URLs finales propias, tipos correctos y contenido coincidente con las fuentes. `check_site()` sobre la copia descargada sin errores; tres consultas robots 404. [Evidencia](artifacts/public-validation.json). | Cumplido; T-004 completada |

Cobertura: [REQ-010](../../project-definition.md#req-010), [REQ-007](../../project-definition.md#req-007), [REQ-008](../../project-definition.md#req-008). Los diez requisitos de la definición tienen identificadores y anclas explícitas únicas y consistentes; las referencias de la intención existen. El [plan](visibilidad-en-buscadores.plan.md) y las [tareas](visibilidad-en-buscadores.tasks.md) conservan sus identificadores y enlaces.

## Revisión semántica de las páginas

| Pareja | Tema y equivalencia revisados |
|---|---|
| [Portada EN](../../../docs/index.html) / [ES](../../../docs/es/index.html) | Desarrollo dirigido por intenciones, agentes de IA, dirección humana y conocimiento versionado; cinco principios y acceso a las guías. |
| [Flujo EN](../../../docs/how-it-works.html) / [ES](../../../docs/es/como-funciona.html) | Orientación transversal, ciclo, dos modos del plan, responsabilidades y límites de independencia del agente. |
| [Estructura EN](../../../docs/structure.html) / [ES](../../../docs/es/estructura.html) | Documentos, trazabilidad, registros de iteración y recuperación selectiva del contexto; se mantienen fechas y fuentes de los ejemplos históricos. |
| [Skills EN](../../../docs/skills.html) / [ES](../../../docs/es/skills.html) | Cinco ayudas opcionales, invocación según agente y distinción entre exportar documentación y consultar trazabilidad. |
| [Instalación EN](../../../docs/installation.html) / [ES](../../../docs/es/instalacion.html) | Fuentes oficiales, incorporación conservando Git, herramientas, licencia, ejemplos y primera iteración. |
| [Ejemplos EN](../../../docs/examples.html) / [ES](../../../docs/es/ejemplos.html) | Traza real de la primera iteración frente a escenario CSV expresamente ilustrativo. |

La revisión SEO no revalida las descargas ni todos los destinos externos de las guías: esas evidencias pertenecen a sus iteraciones. No se añadieron promesas de compatibilidad universal, indexación o posición en resultados.

## Ejecución y evidencias

- Comprobación estática: `py -3 tests/seo.py` devolvió salida 0 y doce páginas coherentes. `--write-sitemap` generó el XML después de validar los HTML. [Herramienta y mantenimiento](../../../tests/README.md), [comprobador](../../../tests/seo.py), [sitemap](../../../docs/sitemap.xml).
- Pruebas: `py -3 -m unittest discover -s tests -p 'test_*.py' -v`: **11/11 correctas**. Alteran copias temporales y detectan errores reales de enlaces, recursos, fragmentos, idioma, metadatos, canónicas, alternas, restricciones de indexación, encabezados, caracteres deteriorados e inventario/XML del sitemap. Verifican que una fuente inválida no sobrescribe el sitemap. [Salida](artifacts/static-tests.txt), [pruebas](../../../tests/test_seo.py).
- Navegador: Playwright CLI 0.1.25 invocó [browser-seo.js](../../../tests/browser-seo.js) con Microsoft Edge 158.0.4370.45 y [preview.py](../../../tests/preview.py). Se crearon ocho contextos aislados: dos bases × dos estados de JavaScript × dos anchuras. Cada uno comprobó las doce páginas y, adicionalmente, los cambios de idioma en ambos sentidos, la navegación española y el acceso al sitemap. El JSON conserva las 96 combinaciones, cero errores y la huella SHA-256 del script ejecutado. [Resultado](artifacts/browser-results.json), [captura móvil sin JavaScript](artifacts/seo-home-es-390.png), [captura de escritorio sin JavaScript](artifacts/seo-home-es-1440.png).
- Diagramas: PlantUML 1.2024.3 generó los seis SVG de T-001 a T-003; todos tienen raíz `svg`, carecen de mensajes de error y conservan enlaces relativos a archivos existentes. Se abrieron en Edge la muestra SVG del entorno y el diagrama de componentes de T-002 para su revisión visual. No se afirma que se haya probado un visor interactivo del editor.
- Sondeo público inicial (histórico, anterior a la confirmación de publicación): GET HTTPS sin credenciales a portada, sitemap y `https://sencif.github.io/robots.txt`: **404 en los tres destinos**, sin cambio de URL. Las cabeceras 404 no incluyen `X-Robots-Tag` ni `Link`; no permiten inferir las políticas de los futuros documentos publicados. [Resultado completo](artifacts/public-probe.json). El primer intento desde el entorno restringido falló por conexión denegada; el sondeo efectivo se realizó con permisos de red y sus respuestas se registraron sin modificar el alojamiento.
- Trazabilidad: se añadieron al [mapa acumulado](../code-map.md) las relaciones de la iteración 8 bajo los tres requisitos, preservando las trazas anteriores. Se comprobaron enlaces Markdown, anclas, fuentes PlantUML y enlaces de los SVG contra los archivos actuales.

## Entorno comprobado mediante la skill environment

| Grupo | Herramienta o capacidad | Necesidad | Versión y destino | Estado y evidencia |
|---|---|---|---|---|
| General | Git | Requerida | 2.56.0.windows.2, máquina Windows del usuario | Operativo: repositorio y estado accesibles; no se crearon commits ni se publicaron cambios. |
| General | PlantUML, Java y Graphviz | Requerida para diagramas | PlantUML 1.2024.3, Java SE y Graphviz 2.44.1, instalación local de VS Code | Operativos: muestra con Source/Result/enlace relativo y seis SVG de tareas generados. |
| Proyecto | Python 3 | Requerida para estas comprobaciones de desarrollo | 3.10.4 mediante `py -3`, Windows x64 | Operativo: comprobador, pruebas y servidor HTTP de las dos bases. `python` del PATH pertenece a otra instalación antigua y no se usa. |
| Proyecto | Node.js y Playwright CLI | Requerida para la regresión | Node 24.22.3; CLI 0.1.25, perfil local | Operativos: prueba de entorno rellenando Test text y pulsando Check mostró `Result: environment-ok`; regresión posterior correcta. La muestra produjo un 404 de favicon ajeno al sitio; la regresión del sitio tuvo cero errores. |
| Proyecto | Edge basado en Chromium | Requerida para ejecutar la prueba disponible | 158.0.4370.45 | Operativo: 96 escenarios. |
| Proyecto | Firefox y WebKit | Verificación de compatibilidad prevista | Sin binarios locales verificados | No ejecutados; no se instalaron navegadores. |
| Editor | Previsualización PlantUML y navegación de enlaces SVG | Recomendada | Se detectaron procesos de VS Code y Codex y la extensión PlantUML local | Pendiente la prueba interactiva del editor. La representación SVG se comprobó en Edge; la resolución de enlaces se comprobó en archivos. |

La consola disponible es PowerShell en Windows y se ejecuta en la máquina del usuario. La consulta detallada del sistema mediante CIM fue denegada en el entorno restringido; no se necesitó para estas comprobaciones. Se usaron directorios temporales y una sesión dedicada de navegador, sin utilizar perfiles personales ni instalar herramientas. El servidor y la sesión creados para la prueba se cierran al terminar.

## Límites de la validación

- T-004 queda completada mediante comprobaciones de solo lectura sobre el alojamiento existente. Las futuras actualizaciones públicas siguen requiriendo autorización expresa conforme a la definición global. El resultado representa las respuestas observadas en ese momento; no se accedió a cuentas de buscadores ni a su estado de indexación.
- No se ha ejecutado una auditoría integral WCAG 2.2 AA ni pruebas en Firefox/WebKit. La verificación de teclado se limita a navegación y menú; los tamaños probados son 390 y 1440 px.
- En GitHub Pages de proyecto, el archivo normativo de robots está en la raíz del origen, no en el prefijo del proyecto. No se añadió un archivo ineficaz en `docs/robots.txt` ni se cambió la configuración del origen. Referencia: [ubicación de robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/create-robots-txt).
- Se utiliza el HTML existente para las alternas y XML simple para el sitemap, siguiendo las guías de [versiones localizadas](https://developers.google.com/search/docs/specialty/international/localized-versions) y [construcción de sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap). No se enviaron solicitudes de indexación ni se accedió a cuentas de buscadores.

## Revisión de continuidad del 2026-12-01

Al retomar las instrucciones de `AGENTS.md` se revisaron la configuración, la definición, la intención, el plan, las tareas, este informe y el mapa acumulado. Los diez requisitos conservan identificadores únicos y anclas explícitas inmediatamente antes de sus encabezados; las referencias de la intención existen. El plan mantiene la cobertura de los siete criterios y no requiere cambios funcionales.

Se ejecutaron nuevamente `py -3 tests/seo.py` y `py -3 -m unittest discover -s tests -p 'test_*.py' -v`: doce páginas coherentes y **11/11 pruebas correctas**, ambos comandos con salida 0. Se comprobaron 718 enlaces Markdown y sus anclas en el plan, las tareas, el informe y el mapa; los seis SVG mantienen XML válido y enlaces relativos a archivos existentes. El mapa conserva las relaciones de la iteración con las fuentes actuales, sin altas, bajas ni cambios de operaciones que incorporar.

La evidencia previa de navegador contiene 96 escenarios sin errores y su huella SHA-256 coincide con el script actual. En esta revisión no se repitieron las pruebas de navegador, la generación PlantUML ni el sondeo público; sus resultados anteriores se conservan como tales. La URL definitiva y su confirmación se recuperaron de los registros existentes. En esa revisión se mantuvieron los estados de las tareas: T-004 continuaba pendiente de publicación autorizada y validación pública. Este estado histórico queda sustituido por la comprobación pública descrita a continuación. No se modificaron el código, el alojamiento ni la configuración de aprobación.

## Cierre del 2026-12-02 y validación pública del 2026-12-01

La definición global actual confirma que el sitio ya está publicado y permite comprobarlo sin una nueva autorización de publicación. Se revisó el plan en modo continuo, se conservó el alcance y se sustituyó el supuesto de publicación pendiente por la comprobación del alojamiento existente. No se modificaron la definición, la intención, el código del sitio ni `approved-plan`.

Se añadió [public_seo.py](../../../tests/public_seo.py), con las operaciones `fetch()` y `main()`, y se ejecutó `py -3 tests/public_seo.py --output .agents/iterations/iteration-8/artifacts/public-validation.json`: **salida 0; 17 archivos comprobados y tres peticiones robots**. Las doce páginas, el sitemap y los cuatro recursos respondieron HTTP 200 sin redirecciones, con URL final propia y tipo correcto. Se conservaron cabeceras y huellas SHA-256 de las respuestas y fuentes. Los cuerpos coinciden con los locales al normalizar CRLF en texto; el favicon se compara byte a byte. `check_site()` sobre la copia temporal realmente descargada verificó metadatos, enlaces y fragmentos, recursos, idiomas, alternas, canónicas, jerarquía e inventario del sitemap, sin errores. [Evidencia completa](artifacts/public-validation.json).

Ninguna de las diecisiete respuestas incluye `X-Robots-Tag` ni `Link`. El robots normativo del origen respondió 404 para un agente genérico y para las cadenas de agente `Googlebot` y `Bingbot`. La ausencia de reglas suministradas no introduce un bloqueo por robots: [RFC 9309, sección 2.3.1.3](https://www.rfc-editor.org/rfc/rfc9309.html#section-2.3.1.3), [tratamiento de errores de Google](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec#handling-of-errors-and-http-status-codes). Son respuestas a esas cabeceras y una interpretación del protocolo; no prueban visitas ni decisiones de rastreadores reales. El script exige revisión manual si aparece una política robots o cabeceras HTTP adicionales.

La consulta web integrada no pudo abrir estas URLs y el primer intento HTTPS restringido fue denegado por conexión; las respuestas efectivas se obtuvieron después mediante Python con permisos de red, sin credenciales ni modificación del alojamiento. El sondeo inicial 404 se conserva como evidencia histórica, sin extrapolar sus resultados al alojamiento actual.

Se repitieron el comprobador local y las once pruebas de detección: doce páginas coherentes y **11/11 pruebas correctas**, ambos con salida 0. No se repitieron los 96 escenarios de navegación: no cambió la interfaz y se contrastó la huella del script con la evidencia existente. Se verificaron nuevamente Git 2.56.0.windows.2, Python 3.10.4, Java 21.0.1 y PlantUML 1.2024.3 con Graphviz 2.44.1. La muestra PlantUML generó SVG correcto y la muestra de Playwright CLI completó entrada y clic mostrando `Result: environment-ok`; el único 404 fue el favicon de esa muestra ajena al sitio.

Se generaron y revisaron los diagramas de [componentes](artifacts/T-004-components.svg) y [secuencia](artifacts/T-004-sequence.svg), incluidos sus fuentes PlantUML y enlaces relativos. Se actualizaron T-004 y el mapa acumulado bajo los tres requisitos cubiertos, preservando la trazabilidad anterior. Las comprobaciones de editor interactivo, Firefox/WebKit y auditoría integral WCAG siguen sin ejecutarse y no se declaran superadas.

La verificación final comprueba los enlaces Markdown y sus anclas del plan, tareas, informe, mapa y README de pruebas; también las ocho raíces SVG, la ausencia de errores PlantUML, todos sus enlaces relativos y los enlaces de sus fuentes. Las huellas del script público y de los diecisiete archivos locales coinciden con la evidencia HTTPS; la huella y los 96 escenarios de navegador previos siguen vigentes. Las cuatro tareas están marcadas y `git diff --check` no detecta errores de formato.

## Participación de agentes de IA

| Agente | Proveedor | Modelo | Actividades | Fecha |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 | Lectura de configuración, definición, intención, mapa y fuentes; comprobación de requisitos; planificación y revisión; correcciones editoriales bilingües; sitemap, comprobador y pruebas; diagnóstico funcional de herramientas; once pruebas estáticas y 96 escenarios Edge; sondeo público HTTPS; generación y verificación de PlantUML/SVG; informe, evidencias y actualización del mapa de código; revisión de continuidad, nueva ejecución de las once pruebas y del comprobador SEO, verificación de 718 enlaces y seis SVG, contraste de la evidencia previa de navegador y revisión del mapa sin cambios de inventario; comprobador HTTPS reproducible, contraste de diecisiete archivos y tres respuestas robots, nueva regresión estática y verificación funcional de herramientas | 2026-12-01 |
| Codex | OpenAI | GPT-6 | Revisión final del plan, generación y revisión de diagramas/SVG de T-004, actualización de tareas, validación y mapa acumulado, verificación final de enlaces y evidencias | 2026-12-02 |
