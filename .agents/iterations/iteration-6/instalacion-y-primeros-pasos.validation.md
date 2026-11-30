# Informe de validación: Instalación y primeros pasos con Sencif

Fecha de ejecución: 2026-11-30.

## Resultado

Se implementaron y validaron localmente [T-001](instalacion-y-primeros-pasos.tasks.md#t-001), [T-002](instalacion-y-primeros-pasos.tasks.md#t-002) y [T-003](instalacion-y-primeros-pasos.tasks.md#t-003), según los criterios de [REQ-003](../../project-definition.md#req-003) y la equivalencia bilingüe de [REQ-007](../../project-definition.md#req-007). [T-004](instalacion-y-primeros-pasos.tasks.md#t-004) sigue pendiente: la comprobación directa de acceso público se realizará antes de publicar. Conforme a las reglas del proyecto, la iteración aún no se declara terminada.

La guía se contrastó con `README.md`, `CHANGELOG.md`, `LICENSE` y `TRADEMARK.md` de la copia local vecina `../Sencif`, commit `7338c72`. El changelog de esa copia identifica la referencia documental como 1.0.0; el commit local no tiene una etiqueta de release. Esto respalda el contenido consultado, no la disponibilidad pública de un paquete.

## Criterios de éxito

1. **Incorporación a proyectos nuevos y existentes — Cumplido.** Las páginas explican cómo conservar `.git`, copiar y combinar `AGENTS.md` y `.agents/`, mantener el README de la aplicación, revisar exclusiones de Git y evitar `git init` dentro de un repositorio existente. Se contrastó con el README local de Sencif.
2. **Prerrequisitos y herramientas — Cumplido.** La guía diferencia herramientas del proyecto y de Sencif, identifica PlantUML como necesario para generar los diagramas, Git como recomendado, Python como dependiente del proyecto o de ciertos scripts, y Java/Graphviz como dependientes del método de instalación y los diagramas. No atribuye dependencias de ejecución a la web.
3. **Licencia, marca y ejemplos — Cumplido.** Las indicaciones MIT, la política de marca y la adaptación o retirada del ejemplo SimpleCalc y `arch.puml` se contrastaron con las fuentes locales correspondientes. La página conserva por separado la licencia y la política propias de cada proyecto.
4. **Primera intención e iteración — Cumplido.** Los cuatro valores de `current.conf`, la preparación de la intención y la explicación de los modos de ejecución se contrastaron con el README e `.agents/index.md` de Sencif. La presentación acordada y el resumen de la primera iteración real se compararon con la intención, el plan, las tareas y la validación de iteration-1. Los cuatro enlaces del ejemplo se presentan como restringidos mientras su repositorio no esté disponible públicamente.
5. **Repositorio y paquetes oficiales — Parcial; puerta previa a publicación pendiente.** La guía dirige al repositorio y a Releases, indica que no ofrece un paquete público y no presenta la URL de Releases como descarga disponible. La definición global declara el repositorio privado y sitúa la release después de completar Sencif Web. La consulta web directa no devolvió contenido (cache miss), por lo que no se confirmó el acceso público ni la release 1.0.0; [T-004](instalacion-y-primeros-pasos.tasks.md#t-004) permanece sin marcar.
6. **Equivalencia y navegación bilingües — Cumplido localmente.** Las dos guías mantienen la misma estructura y anclas. Se comprobaron `lang`, `hreflang`, idioma activo, un `h1`, identificadores únicos, ausencia de fragmentos internos sin destino y estado HTTP 200 de todas las rutas internas locales.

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

## Pruebas no ejecutadas y límites

- Firefox y WebKit no se ejecutaron; la validación de navegador de esta pasada se limita a Edge basado en Chromium.
- No se ejecutó una auditoría automatizada completa de WCAG 2.2 AA. Se comprobaron manualmente contenido semántico básico, foco y navegación por teclado, idioma y presentación adaptable; estas comprobaciones no certifican conformidad completa.
- No se comprobó el acceso público a GitHub Releases, a los cuatro registros de Sencif Web ni a la URL publicada del sitio. Son verificaciones previas a publicación y siguen pendientes; la copia local no acredita acceso público.
- No se ejecutó una suite de pruebas propia de la web. La regresión se hizo en las ocho páginas existentes junto con las dos nuevas mediante Playwright.

## Estado de tareas

- T-001: completada, con diagramas PlantUML y SVG verificados.
- T-002: completada, con diagramas PlantUML y SVG verificados.
- T-003: completada, con diagramas PlantUML y SVG verificados.
- T-004: pendiente de comprobación directa de acceso público antes de la publicación.

## AI Agent Participation

| Agent | Provider | Model | Activities | Date |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 | Revisión de fuentes, planificación, contraste con el mapa y preparación de los casos de uso y tareas | 2026-11-29 |
| Codex | OpenAI | GPT-6 | Revisión de consistencia del plan, implementación bilingüe, ajuste responsive, diagramas, validación local y actualización del mapa acumulado | 2026-11-30 |