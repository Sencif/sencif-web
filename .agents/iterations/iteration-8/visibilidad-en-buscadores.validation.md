# Validación: Visibilidad en buscadores

## Resultado

**Preparación y validación local completadas el 2026-12-01; intención parcialmente validada.** T-001, T-002 y T-003 están completadas. T-004 sigue pendiente de publicación autorizada y comprobación del alojamiento. La portada y el sitemap definitivos todavía responden HTTP 404. No se declara la iteración íntegramente completada ni se acredita indexación efectiva.

El responsable confirmó en esta sesión `https://sencif.github.io/sencif-web/` como URL definitiva. Se conservaron las doce canónicas y sus alternas correctas, se precisaron las descripciones de las portadas, se repararon caracteres deteriorados de cuatro guías inglesas y se retiraron referencias actuales a un repositorio privado en las dos guías de estructura. El sitemap contiene las doce canónicas, sin rutas internas ni fechas inventadas. La web sigue siendo estática, sin nuevas dependencias de ejecución ni compilación.

## Criterios de éxito

| Criterio de la intención | Comprobaciones y evidencias | Resultado |
|---|---|---|
| 1. Metadatos y contenido descriptivo propios | Revisión de las seis parejas, títulos/descripciones distintos, un H1 descriptivo y jerarquía sin saltos. `seo.py` y recorrido de navegador. | Cumplido localmente |
| 2. Acceso mediante enlaces HTML, sin JavaScript | Grafo desde la portada, resolución de destinos y fragmentos de los doce HTML y de sus recursos. Menús de ambas portadas y selector en los 96 escenarios, incluidos contextos con JavaScript desactivado. | Cumplido localmente |
| 3. Equivalencia, idioma y versiones canónicas | Revisión semántica; `lang`, canónicas propias y alternas absolutas recíprocas `en`/`es`/`x-default`. Selector bidireccional y conservación de `#main` con JavaScript. | Cumplido localmente |
| 4. Sitemap válido, actualizado y público | XML con namespace del protocolo, doce `loc` únicas e igualdad exacta con las canónicas descubiertas. Las pruebas detectan altas, bajas, duplicados y XML roto. Servido HTTP 200 bajo ambas bases locales; la URL pública devuelve 404. | Preparado localmente; acceso público pendiente |
| 5. Ausencia de bloqueos involuntarios | No hay `noindex`, `nofollow` ni restricciones equivalentes en los HTML revisados; no existe `docs/robots.txt`. Las respuestas públicas obtenidas pertenecen a páginas 404 y no acreditan cabeceras ni restricciones del incremento. Robots del origen responde 404. | Verificado en HTML local; alojamiento pendiente |
| 6. Validación y regresión bajo ambas bases | Once pruebas de detección correctas y 96 escenarios Edge a 390/1440 px, raíz y `/sencif-web/`, con/sin JavaScript. Sitemap HTTP 200 en ocho contextos; cero errores de carga/consola o desbordamientos. | Cumplido localmente en Edge |
| 7. Validación posterior a publicación autorizada | Sondeo previo sin credenciales: portada, sitemap y robots del origen responden 404, sin redirección. No se han publicado los cambios ni comprobado los doce documentos y recursos en un alojamiento operativo. | Pendiente; T-004 sin marcar |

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
- Sondeo público: GET HTTPS sin credenciales a portada, sitemap y `https://sencif.github.io/robots.txt`: **404 en los tres destinos**, sin cambio de URL. Las cabeceras 404 no incluyen `X-Robots-Tag` ni `Link`; no permiten inferir las políticas de los futuros documentos publicados. [Resultado completo](artifacts/public-probe.json). El primer intento desde el entorno restringido falló por conexión denegada; el sondeo efectivo se realizó con permisos de red y sus respuestas se registraron sin modificar el alojamiento.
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

## Límites y siguiente comprobación

- Falta autorizar y efectuar la publicación, y después ejecutar T-004: doce canónicas y recursos por HTTPS sin credenciales, XML servido, redirecciones y cabeceras reales, coherencia del contenido publicado y robots del origen para Googlebot, Bingbot y agentes genéricos.
- No se ha ejecutado una auditoría integral WCAG 2.2 AA ni pruebas en Firefox/WebKit. La verificación de teclado se limita a navegación y menú; los tamaños probados son 390 y 1440 px.
- En GitHub Pages de proyecto, el archivo normativo de robots está en la raíz del origen, no en el prefijo del proyecto. No se añadió un archivo ineficaz en `docs/robots.txt` ni se cambió la configuración del origen. Referencia: [ubicación de robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/create-robots-txt).
- Se utiliza el HTML existente para las alternas y XML simple para el sitemap, siguiendo las guías de [versiones localizadas](https://developers.google.com/search/docs/specialty/international/localized-versions) y [construcción de sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap). No se enviaron solicitudes de indexación ni se accedió a cuentas de buscadores.

## Participación de agentes de IA

| Agente | Proveedor | Modelo | Actividades | Fecha |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 | Lectura de configuración, definición, intención, mapa y fuentes; comprobación de requisitos; planificación y revisión; correcciones editoriales bilingües; sitemap, comprobador y pruebas; diagnóstico funcional de herramientas; once pruebas estáticas y 96 escenarios Edge; sondeo público HTTPS; generación y verificación de PlantUML/SVG; informe, evidencias y actualización del mapa de código | 2026-12-01 |
