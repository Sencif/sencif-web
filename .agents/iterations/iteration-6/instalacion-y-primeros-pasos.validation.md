# Informe de validación — Instalación y primeros pasos con Sencif

Fecha de ejecución: 2026-12-01.

## Resultado

Se completaron los seis criterios de la intención y las cuatro tareas de la iteración ([lista de tareas](instalacion-y-primeros-pasos.tasks.md)). Se validó la guía de descarga e incorporación de Sencif según [REQ-003](../../project-definition.md#req-003) y su disponibilidad en ambos idiomas según [REQ-007](../../project-definition.md#req-007). Las comprobaciones corresponden al sitio local y a los recursos públicos enlazados en GitHub.

## Criterios de éxito

1. **Incorporación a proyectos nuevos y existentes — Cumplido.** En ambas guías se comprobaron la extracción en un directorio temporal, la conservación de `.git` y del README del proyecto, la integración de `AGENTS.md` y `.agents/` y la revisión de las exclusiones de Git. Los pasos se contrastaron con `README.md` de Sencif 1.0.0.
2. **Prerrequisitos y herramientas — Cumplido.** Las guías identifican PlantUML para generar los SVG requeridos e indican Git como recomendado, Java y Graphviz según el método de generación y Python o Playwright según el proyecto o sus herramientas. Se contrastaron el README y los documentos operativos de la etiqueta.
3. **Licencia, marca y ejemplos — Cumplido.** Se contrastaron con `LICENSE`, `TRADEMARK.md` y `README.md` la conservación de avisos MIT, la política de marca y el tratamiento del ejemplo SimpleCalc y `arch.puml`.
4. **Primera intención e iteración — Cumplido.** Se contrastaron las cuatro claves de `current.conf` y ambos modos de ejecución con el README y `.agents/index.md`. El resumen y la presentación acordada se comprobaron contra la intención, el plan, las tareas y la validación de la portada bilingüe. Los cuatro enlaces seleccionados devolvieron HTTP 200 sin autenticación.
5. **Repositorio y recursos oficiales — Cumplido.** La API pública confirmó ambos repositorios, la release `v1.0.0` con cero assets añadidos y el commit de la etiqueta. Se comprobó el acceso a la página de la release, el historial y ambas [descargas de archivos fuente](#descargas-verificadas).
6. **Equivalencia y navegación bilingües — Cumplido.** Las dos guías coinciden en contenido, destinos oficiales y anclas. Edge comprobó la navegación por teclado, el menú y las tarjetas, el cambio de idioma conservando la sección y el contenido esencial con JavaScript desactivado. La prueba adaptable incluyó las doce páginas del sitio.

<a id="descargas-verificadas"></a>
## Descargas verificadas

Las peticiones anónimas al repositorio de Sencif, su release e historial, al repositorio de Sencif Web y a los cuatro registros de la portada devolvieron HTTP 200. La API confirmó `visibility=public` en los dos repositorios y que la etiqueta publicada apunta al commit `0b55ed9d039d7f3e22cc40b056372d04f78b74f5` de la copia local limpia `../Sencif`. [Release de Sencif](https://github.com/Sencif/Sencif/releases/tag/v1.0.0) · [Repositorio de Sencif Web](https://github.com/Sencif/sencif-web).

| Archivo de la guía | Resultado final | Tamaño | SHA-256 |
|---|---|---:|---|
| [ZIP](https://github.com/Sencif/Sencif/archive/refs/tags/v1.0.0.zip) | HTTP 200 en `codeload.github.com` | 76 879 bytes | `568dd2e26284a8d45283545893faa0807124d560a075657d1add0557504d57e0` |
| [TAR.GZ](https://github.com/Sencif/Sencif/archive/refs/tags/v1.0.0.tar.gz) | HTTP 200 en `codeload.github.com` | 55 354 bytes | `f28d5cecdf22ab144ba971af232fbd45264917b98268ac0895e2a4b584799ec3` |

Python 3.10 siguió las redirecciones con `urllib`, descargó los dos archivos completos y comprobó el ZIP con `zipfile.testzip()` y el TAR.GZ leyendo todas sus entradas. Los 40 archivos tienen los mismos nombres y SHA-256 en los dos formatos. Los identificadores Git calculados para esos contenidos coinciden con la lista devuelta por `git ls-tree -r -z v1.0.0`. Las descargas se conservaron temporalmente para la prueba.

Un intento previo con `curl.exe` terminó en Schannel (`SEC_E_NO_CREDENTIALS`) antes de recibir respuesta HTTP, y el buscador devolvió un fallo de caché al abrir páginas de GitHub. Las peticiones directas con Python verificaron las URLs anunciadas, siguiendo el patrón oficial de archivos por etiqueta. [Documentación de GitHub](https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives).

## Regresión y trazabilidad

- Playwright CLI 0.1.25, Node.js 24.22.3 y Edge 158.0.4370.45 en Windows. La prueba de entorno confirmó entrada de texto, clic y resultado. El arranque bajo el entorno restringido devolvió `EPERM`; la sesión temporal con permisos de ejecución completó la prueba.
- Las doce páginas devolvieron HTTP 200 desde el servidor local de `docs/`. Se probaron 14 anchuras entre 320 y 1440 px, 168 combinaciones sin desbordamiento ni errores de consola, de aplicación o de carga. Se comprobó la transición de navegación a 980 px. La primera pasada del guion interpretó una navegación al fragmento del mismo documento como si debiera devolver una nueva respuesta HTTP. Se corrigió esa comprobación en el guion temporal y se repitió la regresión.
- Se comprobó la entrada a las guías desde los menús y las tarjetas en ambos idiomas. En móvil, Tab recorrió el enlace de salto, la marca, el selector y el menú, y Enter abrió este último. El selector conservó `#first-iteration` en ambos sentidos, en móvil y escritorio. Con JavaScript desactivado se comprobó el contenido, el menú nativo y el enlace alternativo.
- La revisión estática comprobó el idioma, el título, la descripción, el canonical, los `hreflang`, 338 destinos locales y las anclas equivalentes de las seis parejas de páginas. Las dos portadas, las dos guías y cuatro recursos compartidos devolvieron HTTP 200 al servirlos bajo `/sencif-web/`. Se verificaron los nueve identificadores de requisito y sus anclas y 573 enlaces relativos del plan, las tareas, este informe y el mapa.
- PlantUML 1.2024.3, Java 21.0.1 y Graphviz 2.44.1 generaron el recurso de diagnóstico y los cinco SVG nuevos o actualizados. Se analizaron los ocho SVG de la iteración como XML y se confirmaron los 65 destinos relativos de sus fuentes, contados una vez por diagrama.
- En la regresión anterior se había corregido el desbordamiento del menú español entre 941 y 970 px ampliando el breakpoint del menú móvil a 980 px. Se conservan las capturas verificadas de [escritorio EN](artifacts/installation-desktop-en.png), [móvil EN](artifacts/installation-mobile-en.png), [escritorio ES](artifacts/installation-desktop-es.png) y [móvil ES](artifacts/installation-mobile-es.png).

## Pruebas no ejecutadas

- Firefox y WebKit no se ejecutaron. La instalación local utilizada tiene Chromium y la regresión se hizo en Edge.
- No se ejecutó una auditoría completa de WCAG 2.2 AA. Se comprobó la semántica básica, el foco por teclado y la presentación adaptable.

## Estado de tareas

- [T-001](instalacion-y-primeros-pasos.tasks.md#t-001) — Guías bilingües completadas.
- [T-002](instalacion-y-primeros-pasos.tasks.md#t-002) — Navegación y portadas integradas.
- [T-003](instalacion-y-primeros-pasos.tasks.md#t-003) — Contenido, navegación y presentación validados.
- [T-004](instalacion-y-primeros-pasos.tasks.md#t-004) — Acceso público, descarga, integridad y diagramas verificados.

## Participación de agentes de IA

| Agente | Proveedor | Modelo | Actividades | Fecha |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 | Revisión de fuentes, planificación, contraste con el mapa y preparación de los casos de uso y tareas | 2026-11-29 |
| Codex | OpenAI | GPT-6 | Revisión de consistencia del plan, implementación bilingüe, ajuste responsive, diagramas, validación local y actualización del mapa acumulado | 2026-11-30 |
| Codex | OpenAI | GPT-6 | Comprobación por API de la visibilidad de ambos repositorios, la release, la etiqueta y los cuatro registros. Actualización bilingüe de estados, texto acordado y enlaces al historial y a las URLs canónicas. Revisión de resultados del proxy, Schannel y Playwright en pruebas anteriores. Confirmación HTTP anónima de recursos públicos. Descarga de ZIP y TAR.GZ y comparación con la etiqueta Git. Regresiones HTTP, estáticas y Playwright, incluida la última de 168 combinaciones. Generación y revisión de PlantUML, SVG y enlaces relativos. Actualización del plan, tareas, informe y mapa, incluida la rama de [UC-004](instalacion-y-primeros-pasos.plan.md#uc-004) bajo [REQ-007](../../project-definition.md#req-007) y el cierre de T-004 | 2026-12-01 |
