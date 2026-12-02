# Tareas: Visibilidad en buscadores

Plan: [Visibilidad en buscadores](visibilidad-en-buscadores.plan.md). Requisitos: [REQ-010](../../project-definition.md#req-010), [REQ-007](../../project-definition.md#req-007), [REQ-008](../../project-definition.md#req-008).

<a id="t-001"></a>
## T-001 — Revisar metadatos y contenido bilingüe

- [x] Completadas la revisión, las correcciones editoriales y los diagramas.
- Caso de uso: [UC-001](visibilidad-en-buscadores.plan.md#uc-001).
  - Componente HTML público, sin operaciones públicas: [portada EN](../../../docs/index.html), [portada ES](../../../docs/es/index.html), [flujo EN](../../../docs/how-it-works.html), [flujo ES](../../../docs/es/como-funciona.html), [estructura EN](../../../docs/structure.html), [estructura ES](../../../docs/es/estructura.html), [skills EN](../../../docs/skills.html), [skills ES](../../../docs/es/skills.html), [instalación EN](../../../docs/installation.html), [instalación ES](../../../docs/es/instalacion.html), [ejemplos EN](../../../docs/examples.html) y [ejemplos ES](../../../docs/es/ejemplos.html).
  - Se precisaron las descripciones de portada, se corrigieron caracteres deteriorados en cuatro guías inglesas y se retiraron afirmaciones actuales de repositorio privado en las dos guías de estructura. Las seis parejas mantienen tema, contenido y funcionalidad equivalentes.
  - Diagramas: [componentes PlantUML](artifacts/T-001-components.puml), [componentes SVG](artifacts/T-001-components.svg), [secuencia PlantUML](artifacts/T-001-sequence.puml), [secuencia SVG](artifacts/T-001-sequence.svg).

<a id="t-002"></a>
## T-002 — Incorporar y mantener el sitemap

- [x] Creados y comprobados sitemap, herramienta de mantenimiento, pruebas y diagramas.
- Casos de uso: [UC-002](visibilidad-en-buscadores.plan.md#uc-002), [UC-003](visibilidad-en-buscadores.plan.md#uc-003).
  - Componente de descubrimiento: [sitemap.xml](../../../docs/sitemap.xml), con doce entradas `url/loc`; sin operaciones públicas. Reutiliza las doce páginas de T-001 como fuente de canónicas.
  - Componente de desarrollo [seo.py](../../../tests/seo.py): constantes `BASE_URL`, `DOCS`, `NS`; operaciones [load_pages()](../../../tests/seo.py), [check_site()](../../../tests/seo.py), [write_sitemap()](../../../tests/seo.py), [main()](../../../tests/seo.py). Clase [PageParser](../../../tests/seo.py), datos `tags`, `titles`, `headings`, `text` y callbacks [handle_starttag()](../../../tests/seo.py), [handle_endtag()](../../../tests/seo.py), [handle_data()](../../../tests/seo.py).
  - Clase [SeoChecks](../../../tests/test_seo.py): datos `root` y `temp`; operaciones [setUp()](../../../tests/test_seo.py), [change()](../../../tests/test_seo.py), [assert_problem()](../../../tests/test_seo.py), [test_current_site()](../../../tests/test_seo.py), [test_broken_fragment_and_resource()](../../../tests/test_seo.py), [test_missing_description_and_wrong_language()](../../../tests/test_seo.py), [test_wrong_canonical_and_nonreciprocal_alternate()](../../../tests/test_seo.py), [test_indexing_restrictions_and_generation_safety()](../../../tests/test_seo.py), [test_stale_sitemap_and_regeneration()](../../../tests/test_seo.py), [test_duplicate_sitemap()](../../../tests/test_seo.py), [test_new_and_removed_pages_are_detected()](../../../tests/test_seo.py), [test_invalid_xml()](../../../tests/test_seo.py), [test_missing_primary_heading()](../../../tests/test_seo.py), [test_damaged_text_encoding()](../../../tests/test_seo.py).
  - [Comandos y límites de mantenimiento](../../../tests/README.md), sin operaciones públicas. Las herramientas quedan fuera de `docs/` y no intervienen en la ejecución ni publicación de la web.
  - Diagramas: [componentes PlantUML](artifacts/T-002-components.puml), [componentes SVG](artifacts/T-002-components.svg), [secuencia PlantUML](artifacts/T-002-sequence.puml), [secuencia SVG](artifacts/T-002-sequence.svg).

<a id="t-003"></a>
## T-003 — Ejecutar y documentar la validación local

- [x] Verificadas las herramientas, ejecutadas las pruebas locales y actualizados diagramas y trazabilidad.
- Casos de uso: [UC-001](visibilidad-en-buscadores.plan.md#uc-001), [UC-002](visibilidad-en-buscadores.plan.md#uc-002), [UC-003](visibilidad-en-buscadores.plan.md#uc-003).
  - Las doce páginas de T-001 se verificaron con [browser-seo.js](../../../tests/browser-seo.js), callback `async (page)` sin operaciones exportadas: 96 escenarios con Edge 158, dos bases, dos anchuras y JavaScript activado/desactivado. Se comprobaron los menús de ambas portadas por teclado y el selector bidireccional.
  - Servidor de desarrollo [preview.py](../../../tests/preview.py): clase `PreviewHandler`, operación [translate_path()](../../../tests/preview.py), y [main()](../../../tests/preview.py); expone `docs/` bajo las dos bases locales, limitado a loopback.
  - Recursos reutilizados: [site.css](../../../docs/assets/site.css), [language-switcher.js](../../../docs/assets/language-switcher.js), [logotipo](../../../docs/assets/sencif-logo-dark.svg) y [favicon](../../../docs/assets/favicon.ico). CSS y gráficos no tienen operaciones públicas; el selector registra un listener interno de clic y no exporta operaciones.
  - Se ejecutaron [check_site()](../../../tests/seo.py) y la clase [SeoChecks](../../../tests/test_seo.py) con las operaciones detalladas en T-002: once pruebas correctas. [Resultados estáticos](artifacts/static-tests.txt), [resultados de navegador](artifacts/browser-results.json), [captura móvil sin JavaScript](artifacts/seo-home-es-390.png), [captura de escritorio sin JavaScript](artifacts/seo-home-es-1440.png).
  - Los seis SVG tienen raíz XML correcta, no muestran errores PlantUML y conservan enlaces relativos válidos. Se revisó visualmente la muestra de entorno y el diagrama de componentes de T-002.
  - Diagramas: [componentes PlantUML](artifacts/T-003-components.puml), [componentes SVG](artifacts/T-003-components.svg), [secuencia PlantUML](artifacts/T-003-sequence.puml), [secuencia SVG](artifacts/T-003-sequence.svg).

<a id="t-004"></a>
## T-004 — Validar el alojamiento público

- [x] Verificadas las doce canónicas, el sitemap y sus recursos por HTTPS; contrastadas cabeceras, contenido publicado y robots del origen; generados y comprobados los diagramas/SVG.
- Caso de uso: [UC-003](visibilidad-en-buscadores.plan.md#uc-003).
  - Componente de comprobación pública [public_seo.py](../../../tests/public_seo.py): operaciones [fetch()](../../../tests/public_seo.py) y [main()](../../../tests/public_seo.py); el manejador local `Redirects.redirect_request()` registra redirecciones y exige destinos HTTPS sin credenciales. Expone evidencias de respuesta, cabeceras, huellas y errores en JSON.
  - Reutiliza [check_site()](../../../tests/seo.py), [load_pages()](../../../tests/seo.py) y [PageParser](../../../tests/seo.py) con [handle_starttag()](../../../tests/seo.py), [handle_endtag()](../../../tests/seo.py) y [handle_data()](../../../tests/seo.py), sobre las fuentes y una copia temporal de las respuestas públicas.
  - HTML contrastado, sin operaciones públicas: [index.html](../../../docs/index.html), [es/index.html](../../../docs/es/index.html), [how-it-works.html](../../../docs/how-it-works.html), [es/como-funciona.html](../../../docs/es/como-funciona.html), [structure.html](../../../docs/structure.html), [es/estructura.html](../../../docs/es/estructura.html), [skills.html](../../../docs/skills.html), [es/skills.html](../../../docs/es/skills.html), [installation.html](../../../docs/installation.html), [es/instalacion.html](../../../docs/es/instalacion.html), [examples.html](../../../docs/examples.html), [es/ejemplos.html](../../../docs/es/ejemplos.html).
  - Fuentes estáticas: [sitemap.xml](../../../docs/sitemap.xml), [site.css](../../../docs/assets/site.css), [language-switcher.js](../../../docs/assets/language-switcher.js), [logotipo](../../../docs/assets/sencif-logo-dark.svg) y [favicon](../../../docs/assets/favicon.ico); sin nuevas operaciones públicas en el sitio.
  - [Evidencia pública](artifacts/public-validation.json): diecisiete HTTP 200 sin redirección, contenido coincidente con el incremento local normalizando CRLF únicamente en texto, tipos correctos y sin `X-Robots-Tag` ni `Link`. Tres peticiones al robots del origen (agente genérico, Googlebot, Bingbot) responden 404, sin reglas suministradas. No se emulan decisiones de rastreadores ni se acredita indexación efectiva.
  - El [sondeo inicial](artifacts/public-probe.json) con 404 se conserva como evidencia histórica, superada por la comprobación del sitio ya publicado que confirma la definición global. No se ha desplegado ni modificado el alojamiento. [Comandos y límites](../../../tests/README.md).
  - Diagramas: [componentes PlantUML](artifacts/T-004-components.puml), [componentes SVG](artifacts/T-004-components.svg), [secuencia PlantUML](artifacts/T-004-sequence.puml), [secuencia SVG](artifacts/T-004-sequence.svg).
