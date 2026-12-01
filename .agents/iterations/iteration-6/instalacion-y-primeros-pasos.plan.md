# Plan de trabajo: Instalación y primeros pasos con Sencif

## Referencias y alcance

- Intención: [Instalación y primeros pasos con Sencif](../../intention-catalog/instalacion-y-primeros-pasos/instalacion-y-primeros-pasos.md).
- Definición global: [REQ-003](../../project-definition.md#req-003) y [REQ-007](../../project-definition.md#req-007) para la equivalencia bilingüe.
- Fecha de planificación: 29 de noviembre de 2026.

La iteración añade una guía estática en inglés y español para incorporar Sencif a proyectos nuevos o existentes, distinguir las herramientas requeridas de las opcionales, conservar Git y la documentación propia del proyecto, adaptar o retirar los ejemplos, respetar la licencia y la política de marca, y preparar la primera intención y la iteración. Incluye un ejemplo narrado de la primera iteración real de Sencif Web y enlaces a sus cuatro registros seleccionados. En la planificación del 29 de noviembre el repositorio oficial figuraba como privado en la definición global; la definición vigente ya lo identifica como público. La comprobación pública actual confirma que `Sencif/Sencif` es público y la URL de `Sencif/sencif-web` devuelve 404; sus cuatro registros siguen sin acceso público confirmado. La release `v1.0.0` no tiene assets añadidos y GitHub devuelve enlaces ZIP/TAR para sus fuentes. La descarga directa no pudo comprobarse porque este entorno no logra conectar con el proxy local configurado.

Para redactar el procedimiento se consultaron `README.md`, `CHANGELOG.md`, `LICENSE` y `TRADEMARK.md` en la copia local vecina `../Sencif/`, limpia y fijada en el commit `0b55ed9d039d7f3e22cc40b056372d04f78b74f5`. La API pública confirma que el tag remoto `v1.0.0` apunta al mismo commit y que la release está publicada sin assets adicionales; GitHub devuelve URLs de archivo fuente ZIP/TAR. La comprobación HTTP directa de esas descargas no terminó porque la conexión se cerró inesperadamente. No se anuncian instaladores ni paquetes precompilados.

## Reutilización y punto de partida

El [mapa acumulado](../code-map.md) ya contiene la rama [REQ-003](../../project-definition.md#req-003) de esta iteración y registra el trabajo realizado. Se reutilizaron las ocho páginas HTML bilingües existentes, la navegación de escritorio y móvil, las tarjetas de las portadas, la hoja de estilos común y el selector de idioma. La guía reside en `docs/installation.html` y `docs/es/instalacion.html`; el mapa mantiene sus relaciones con las tareas que añadieron el acceso desde navegación y portadas. La guía no añade dependencias a la web ni publica los documentos internos de `.agents`.

## Casos de uso

<a id="uc-001"></a>
### UC-001 — Incorporar Sencif sin sustituir el proyecto

**Actor:** desarrollador o equipo de ingeniería.

La persona identifica cómo preparar el directorio de destino y aplicar la distribución de Sencif a un proyecto nuevo o existente, manteniendo el repositorio Git, la documentación y las instrucciones propias del proyecto. Si ya existe `AGENTS.md` o `.agents/`, integra su contenido sin sobrescribirlo.

**Requisito:** [REQ-003](../../project-definition.md#req-003).

<a id="uc-002"></a>
### UC-002 — Preparar herramientas y adaptar la distribución

**Actor:** desarrollador o equipo de ingeniería.

La persona distingue los requisitos de su propio proyecto de las herramientas de Sencif, reconoce las herramientas opcionales y adapta o retira el ejemplo SimpleCalc. Conserva los avisos MIT y sigue por separado la política de marca.

**Requisito:** [REQ-003](../../project-definition.md#req-003).

<a id="uc-003"></a>
### UC-003 — Configurar y comprender la primera iteración

**Actor:** desarrollador o equipo de ingeniería.

La persona prepara una intención aplicable, configura los cuatro valores de `current.conf` y solicita al agente que ejecute la iteración según `AGENTS.md` e `.agents/index.md`. Consulta un ejemplo real de Sencif Web y distingue los registros seleccionados del trabajo futuro.

**Requisito:** [REQ-003](../../project-definition.md#req-003).

<a id="uc-004"></a>
### UC-004 — Consultar la guía en inglés o español

**Actor:** persona visitante.

La persona accede a la guía desde las páginas existentes, identifica el idioma activo y llega a su equivalente en inglés o español desde escritorio o móvil.

**Requisitos:** [REQ-003](../../project-definition.md#req-003) y [REQ-007](../../project-definition.md#req-007).

## Tareas propuestas

### T-001 — Crear la guía bilingüe de instalación y primeros pasos

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002), [UC-003](#uc-003), [UC-004](#uc-004).

Crear las dos páginas con los prerrequisitos y herramientas opcionales, la incorporación para proyectos nuevos y existentes, las instrucciones de Git y de combinación de archivos, la adaptación de ejemplos, las indicaciones MIT y de marca, y la preparación de la primera iteración. Basarse en las fuentes de la etiqueta publicada v1.0.0. Indicar que la release no tiene assets adicionales y enlazar sus archivos fuente ZIP/TAR generados por GitHub. Presentar la primera iteración real de Sencif Web y enlazar la intención, el plan, las tareas y la validación con su estado de acceso claramente indicado.

### T-002 — Integrar la guía en la navegación y las portadas

**Casos de uso:** [UC-001](#uc-001), [UC-004](#uc-004).

Incorporar la página en los menús de escritorio y móvil de las páginas existentes y de las nuevas. Convertir en enlaces las tarjetas de instalación de ambas portadas. Mantener equivalentes las etiquetas, los destinos y los enlaces alternos de idioma.

### T-003 — Validar contenido, navegación y presentación

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002), [UC-003](#uc-003), [UC-004](#uc-004).

Contrastar los pasos y avisos con el README, CHANGELOG, LICENSE y TRADEMARK de la copia local; verificar que se conserva la distinción entre fuentes normativas, prerequisitos del proyecto y herramientas Sencif. Comprobar enlaces, anclas, idioma, navegación, teclado, accesibilidad básica y diseño adaptable en las ocho páginas existentes y las dos nuevas. Ejecutar los recorridos locales con Playwright CLI si está operativo y generar y validar los diagramas PlantUML y SVG de las tareas completadas.

### T-004 — Confirmar el acceso público antes de publicar el sitio

**Casos de uso:** [UC-003](#uc-003).

Antes de publicar la web, verificar directamente la descarga de los archivos fuente ZIP/TAR anunciados y el acceso público al repositorio de Sencif Web y a los cuatro registros seleccionados del ejemplo. La release v1.0.0 y sus URLs fuente ya se confirmaron en la API pública de GitHub; actualizar los estados y enlaces pendientes solo con evidencia de acceso. Mantener esta tarea sin completar hasta resolver las comprobaciones restantes.

## Criterios de éxito y comprobaciones previstas

1. La guía explica cómo incorporar Sencif en proyectos nuevos y existentes, cómo conservar el repositorio Git y cómo integrar `AGENTS.md` y `.agents/` sin sobrescribir archivos propios. Se contrastará con el README de Sencif y se revisará que los pasos no propongan inicializar otro repositorio dentro de uno existente.
2. La guía separa las herramientas necesarias para el proyecto, los requisitos generales de Sencif y las herramientas opcionales, y no atribuye dependencias de ejecución al código de la aplicación. Se contrastarán las listas con el README y con la definición tecnológica de Sencif Web.
3. La guía explica la conservación de la licencia MIT, el alcance separado de la política de marca y el tratamiento de los ejemplos SimpleCalc y `arch.puml`. Se contrastará con LICENSE, TRADEMARK y README.
4. La guía describe la selección de la primera intención y la configuración de la iteración conforme a los documentos operativos. Incluye la presentación acordada, un resumen fiel de la primera iteración real de Sencif Web y enlaces seleccionados a sus registros. Se comparará con intención, plan, tareas y validación de la iteración 1; su acceso público seguirá pendiente mientras GitHub no permita resolver esos archivos.
5. El repositorio y los recursos oficiales se identifican con su estado real; no se presenta ningún enlace inaccesible o paquete inexistente como descarga operativa. La API pública confirma que `Sencif/Sencif` y su release `v1.0.0` están publicados, que no hay assets adicionales y que GitHub devuelve URLs para los archivos fuente ZIP/TAR. La descarga directa de los archivos y el acceso al repositorio de Sencif Web y a los cuatro registros siguen pendientes de comprobación pública.
6. Las versiones inglesa y española son semánticamente equivalentes y alcanzables desde la navegación existente. Se comprobarán `lang`, `hreflang`, selector de idioma, enlaces, navegación de teclado y presentación en anchuras móviles y de escritorio.

## AI Agent Participation

| Agent | Provider | Model | Activities | Date |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 | Revisión de fuentes, planificación, contraste con el mapa y preparación de los casos de uso y tareas | 2026-11-29 |
| Codex | OpenAI | GPT-6 | Revisión de consistencia del plan antes de continuar la ejecución | 2026-11-30 |
| Codex | OpenAI | GPT-6 | Revisión de consistencia del plan con la intención y la definición, comprobación de los nueve identificadores y anclajes REQ, revisión del estado público del repositorio oficial y de Sencif Web, y actualización de los estados pendientes de descarga y registros | 2026-12-01 |
