# Informe de validación: Instalación y primeros pasos con Sencif

Fecha de ejecución: 2026-12-01.

## Resultado

Se implementaron y validaron localmente [T-001](instalacion-y-primeros-pasos.tasks.md#t-001), [T-002](instalacion-y-primeros-pasos.tasks.md#t-002) y [T-003](instalacion-y-primeros-pasos.tasks.md#t-003), según los criterios de [REQ-003](../../project-definition.md#req-003) y la equivalencia bilingüe de [REQ-007](../../project-definition.md#req-007). La página de [Sencif/Sencif](https://github.com/Sencif/Sencif) muestra el repositorio público; la API consultada anteriormente confirma que su release `v1.0.0` está publicada, no tiene assets añadidos y ofrece URLs de fuentes ZIP/TAR. Las guías bilingües enlazan la release y esos archivos e indican que la descarga directa sigue pendiente de comprobación. La URL pública de [Sencif Web](https://github.com/Sencif/sencif-web) devuelve 404 y no confirma el acceso a sus cuatro registros. [T-004](instalacion-y-primeros-pasos.tasks.md#t-004) permanece parcial y la iteración no se declara terminada.

La guía se contrastó con `README.md`, `CHANGELOG.md`, `LICENSE` y `TRADEMARK.md` de la copia local vecina `../Sencif`, limpia y fijada en el commit `0b55ed9d039d7f3e22cc40b056372d04f78b74f5`. La API pública confirma que la etiqueta remota `v1.0.0` apunta al mismo commit y que la release está publicada. Esto vincula las fuentes consultadas a la distribución oficial; no acredita la descarga directa de los archivos fuente.

La definición global vigente identifica el repositorio oficial de Sencif como público, en concordancia con la página actual de GitHub. No se modificó `project-definition.md` durante esta iteración.

## Criterios de éxito

1. **Incorporación a proyectos nuevos y existentes — Cumplido.** Las páginas explican cómo conservar `.git`, copiar y combinar `AGENTS.md` y `.agents/`, mantener el README de la aplicación, revisar exclusiones de Git y evitar `git init` dentro de un repositorio existente. Se contrastó con el README local de Sencif.
2. **Prerrequisitos y herramientas — Cumplido.** La guía diferencia herramientas del proyecto y de Sencif, identifica PlantUML como necesario para generar los diagramas, Git como recomendado, Python como dependiente del proyecto o de ciertos scripts, y Java/Graphviz como dependientes del método de instalación y los diagramas. No atribuye dependencias de ejecución a la web.
3. **Licencia, marca y ejemplos — Cumplido.** Las indicaciones MIT, la política de marca y la adaptación o retirada del ejemplo SimpleCalc y `arch.puml` se contrastaron con las fuentes locales correspondientes. La página conserva por separado la licencia y la política propias de cada proyecto.
4. **Primera intención e iteración — Cumplido.** Los cuatro valores de `current.conf`, la preparación de la intención y la explicación de los modos de ejecución se contrastaron con el README e `.agents/index.md` de Sencif. La presentación acordada y el resumen de la primera iteración real se compararon con la intención, el plan, las tareas y la validación de iteration-1. Los cuatro enlaces del ejemplo se presentan con acceso público no confirmado.
5. **Repositorio y recursos oficiales — Parcial; puerta previa a publicación pendiente.** La página pública de [Sencif/Sencif](https://github.com/Sencif/Sencif) muestra el repositorio como público; la API consultada anteriormente confirma la release `v1.0.0`, sin assets adicionales, y sus URLs fuente ZIP/TAR. La petición HTTP HEAD actual no alcanzó GitHub porque el entorno intenta conectar con el proxy local `127.0.0.1:9`; no se declara verificada la descarga directa. La URL de [Sencif/sencif-web](https://github.com/Sencif/sencif-web) devuelve 404 y el acceso público a los cuatro registros sigue sin confirmación. [T-004](instalacion-y-primeros-pasos.tasks.md#t-004) permanece parcial.
6. **Equivalencia y navegación bilingües — Cumplido con regresión previa y comprobación estática actual.** La regresión previa recorrió 60 combinaciones de páginas y anchuras. La comprobación estática actual verificó en las diez páginas `lang`, un único `h1`, `hreflang`, destinos locales de `href`/`src`, fragmentos, enlaces de navegación a instalación y conjuntos de anclas coincidentes en las cinco parejas de idioma. La interacción de navegador posterior al cambio de texto no se pudo repetir por `EPERM` al iniciar Playwright CLI.

## Comprobaciones ejecutadas

- Playwright CLI 0.1.25 con Node.js 24.22.3 y Microsoft Edge 158.0.4370.45, desde un servidor HTTP local de `docs/` en `127.0.0.1:8766`.
- Las diez páginas inglesas y españolas devolvieron HTTP 200. Se revisaron catorce anchuras (320, 390, 720, 721, 768, 940, 941, 950, 960, 970, 980, 981, 1024 y 1440 px) por página: 140 combinaciones sin desbordamiento horizontal.
- Se verificaron los enlaces de menú y tarjeta en escritorio y móvil en ambos idiomas, el cambio de idioma en las dos direcciones conservando `#adapt`, los recursos locales, los enlaces internos, los metadatos y las seis anclas de la guía.
- La comprobación de teclado confirmó que Tab alcanza el enlace de salto, la marca, el idioma y el resumen del menú móvil; Enter abre el menú y el siguiente Tab alcanza su primer enlace.
- Con `javaScriptEnabled=false`, el contenido principal siguió disponible; el menú nativo `details` se abrió y el enlace HTML llevó de la guía inglesa a la española.
- La primera pasada detectó desbordamiento en español a 941–970 px al reaparecer la navegación de escritorio. Se amplió a 980 px el breakpoint del menú móvil y se repitieron las pruebas: las 140 combinaciones finales quedaron sin desbordamiento.
- Se inspeccionaron las capturas guardadas: [escritorio EN](artifacts/installation-desktop-en.png), [móvil EN](artifacts/installation-mobile-en.png), [escritorio ES](artifacts/installation-desktop-es.png) y [móvil ES](artifacts/installation-mobile-es.png).
- La pasada final del navegador registró cero errores de consola y cero solicitudes fallidas. La primera ejecución de prueba había producido 404 para `/` y `/es/` porque el servidor temporal no resolvía directorios a `index.html`; se corrigió el servidor de prueba y las rutas volvieron a comprobarse con HTTP 200. El 404 inicial fue del servidor temporal, no de las páginas.
- PlantUML 1.2024.3, Java 21.0.1 y Graphviz 2.44.1 generaron los seis SVG de T-001 a T-003. Se validó el SVG de prueba y, para cada artefacto, su raíz XML `svg`, ausencia de mensajes de error y resolución de los enlaces relativos a código y documentos.
- En esta ejecución Playwright CLI 0.1.25 pasó su prueba local de texto, clic y resultado. Después de corregir el servidor temporal para servir HTML con su tipo MIME, la regresión recorrió las diez páginas bilingües a 320, 390, 720, 980, 1024 y 1440 px: 60 combinaciones, sin errores ni desbordamiento. También se confirmó el cambio de idioma en ambos sentidos conservando `#first-iteration`.
- El CLI inicialmente recibió `EPERM` al crear su directorio predeterminado de datos. Se aisló su estado y salida en una carpeta temporal y se completó la prueba local sin alterar dependencias del proyecto. La primera pasada con el servidor temporal incorrecto produjo resultados falsos al servir el HTML como texto; se corrigió el tipo MIME y se repitió la regresión, que terminó sin fallos.
- La API de GitHub confirmó visibilidad pública de `Sencif/Sencif`, la publicación de `v1.0.0`, cero assets adjuntos y las URLs oficiales `zipball_url`/`tarball_url`. La etiqueta remota apunta al commit `0b55ed9d039d7f3e22cc40b056372d04f78b74f5`, igual que la etiqueta de la copia local limpia. `Sencif/sencif-web` y cada uno de los cuatro archivos seleccionados devolvieron 404. La prueba HTTP HEAD de los dos archivos fuente falló por cierre inesperado de conexión.
- Después de actualizar las guías, el servidor temporal local devolvió HTTP 200 para `installation.html`, `es/instalacion.html`, `assets/site.css` y `assets/language-switcher.js`. La comprobación estática confirmó equivalencia de 20 anclas, metadatos de idioma y presencia de los enlaces oficiales.
- En la revalidación actual, `playwright-cli --help` y `--version` funcionaron, pero `open` falló con `EPERM` al crear su archivo de datos predeterminado; al redirigir el estado a la carpeta temporal volvió a fallar con `spawn EPERM`. No se repitió la interacción del navegador después de actualizar el texto.
- Java 21.0.1 está disponible. Aunque `plantuml` y `dot` no están en `PATH`, se encontró PlantUML 1.2024.3 en la extensión local de VS Code y confirmó Graphviz 2.44.1. Se regeneraron los diagramas de componentes y secuencia de T-001 para reflejar el estado público del repositorio y las comprobaciones pendientes. Los seis SVG se analizaron como XML, no contienen mensajes de error y sus 104 enlaces relativos resuelven a archivos existentes; también se comprobaron los destinos enlazados en los seis `.puml`.
- La comprobación estática de las diez páginas confirmó `lang`, `h1`, `hreflang`, cinco parejas con los mismos identificadores, enlaces locales y fragmentos válidos y navegación a la guía de instalación. Se validaron asimismo 493 enlaces relativos del plan, las tareas, este informe y el mapa acumulado.
- La petición HTTP HEAD actual de los archivos ZIP/TAR falló antes de contactar con GitHub porque `curl.exe` intentó usar un proxy local en `127.0.0.1:9`. La página pública del repositorio oficial se pudo consultar; la página de Sencif Web devolvió 404. Las descargas directas y los cuatro registros siguen pendientes de comprobación pública.

## Pruebas no ejecutadas y límites

- Firefox y WebKit no se ejecutaron; la validación de navegador de esta pasada se limita a Edge basado en Chromium.
- No se ejecutó una auditoría automatizada completa de WCAG 2.2 AA. Se comprobaron manualmente contenido semántico básico, foco y navegación por teclado, idioma y presentación adaptable; estas comprobaciones no certifican conformidad completa.
- No se verificó la respuesta HTTP directa de las URLs de archivo fuente porque la conexión con el proxy local falló antes de alcanzar GitHub. La página pública del repositorio de Sencif Web devolvió 404; el acceso público a sus cuatro registros continúa sin confirmación. Estas comprobaciones siguen pendientes antes de publicar.
- La prueba de interacción del navegador posterior al cambio de texto quedó sin ejecutar por `EPERM` al iniciar Playwright CLI. La pasada anterior del mismo día sí completó la regresión de 60 combinaciones antes de esa actualización de contenido; la comprobación estática actual de diez páginas sí pasó.
- No se ejecutó una suite de pruebas propia de la web. La regresión se hizo en las ocho páginas existentes junto con las dos nuevas mediante Playwright.
- Firefox y WebKit no se ejecutaron en esta comprobación actual. La regresión de hoy se limita al navegador Chromium que ejecutó Playwright CLI; las comprobaciones manuales de teclado y JavaScript desactivado se registraron en la pasada anterior.

## Estado de tareas

- T-001: completada, con diagramas PlantUML y SVG verificados.
- T-002: completada, con diagramas PlantUML y SVG verificados.
- T-003: completada, con diagramas PlantUML y SVG verificados.
- T-004: parcial; repositorio y release oficiales confirmados como públicos, sin assets adjuntos, y enlaces fuente añadidos a las guías. Pendiente la descarga directa de ZIP/TAR y el acceso público al repositorio de Sencif Web y a los cuatro registros.

## AI Agent Participation

| Agent | Provider | Model | Activities | Date |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 | Revisión de fuentes, planificación, contraste con el mapa y preparación de los casos de uso y tareas | 2026-11-29 |
| Codex | OpenAI | GPT-6 | Revisión de consistencia del plan, implementación bilingüe, ajuste responsive, diagramas, validación local y actualización del mapa acumulado | 2026-11-30 |
| Codex | OpenAI | GPT-6 | Comprobación del repositorio oficial público y de la release y etiqueta v1.0.0, actualización bilingüe de estados y enlaces, regresión Playwright previa de diez páginas y sesenta anchuras, revisión de enlaces ZIP/TAR, actualización del mapa acumulado, comprobación HTTP local y estática de trazabilidad y diagramas; revalidación de nueve anclajes REQ, diez páginas, 493 enlaces Markdown y seis SVG; actualización y regeneración PlantUML de los diagramas T-001; intento de regresión Playwright sin interacción por EPERM y descarga directa bloqueada por el proxy local | 2026-12-01 |
