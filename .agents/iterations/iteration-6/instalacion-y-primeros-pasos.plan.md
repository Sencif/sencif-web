# Plan de trabajo: Instalación y primeros pasos con Sencif

## Referencias y alcance

- Intención: [Instalación y primeros pasos con Sencif](../../intention-catalog/instalacion-y-primeros-pasos/instalacion-y-primeros-pasos.md).
- Definición global: [REQ-003](../../project-definition.md#req-003) y [REQ-007](../../project-definition.md#req-007) para la equivalencia bilingüe.
- Fecha de planificación: 29 de noviembre de 2026.

La iteración añadirá una guía estática en inglés y español para incorporar Sencif a proyectos nuevos o existentes, distinguir las herramientas requeridas de las opcionales, conservar Git y la documentación propia del proyecto, adaptar o retirar los ejemplos, respetar la licencia y la política de marca, y preparar la primera intención y la iteración. Incluirá un ejemplo narrado de la primera iteración real de Sencif Web y enlaces a sus cuatro registros seleccionados. El repositorio continúa marcado como privado en la definición de Sencif Web; los enlaces a esos registros se identificarán como restringidos hasta la publicación autorizada.

Para redactar el procedimiento se consultaron `README.md`, `CHANGELOG.md`, `LICENSE` y `TRADEMARK.md` en la copia local vecina `../Sencif/`. El changelog local identifica la versión 1.0.0, pero la definición global de este proyecto indica que la primera release pública se hará después de terminar Sencif Web. Se seguirá esa definición: no se presentará ninguna descarga como disponible y se mantendrá una comprobación de publicación pendiente antes de publicar la web.

## Reutilización y punto de partida

El [mapa acumulado](../code-map.md) no contiene todavía una rama para REQ-003. Ya existen ocho páginas HTML bilingües, navegación de escritorio y móvil, tarjetas de las portadas, una hoja de estilos común y un selector de idioma. La iteración reutilizará su estructura de guía, recursos y controles. Creará `docs/installation.html` y `docs/es/instalacion.html`, añadirá el acceso a ambas desde la navegación existente y activará las tarjetas pendientes de instalación en las portadas. No añadirá dependencias a la web ni publicará los documentos internos de `.agents`.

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

Crear las dos páginas con los prerrequisitos y herramientas opcionales, la incorporación para proyectos nuevos y existentes, las instrucciones de Git y de combinación de archivos, la adaptación de ejemplos, las indicaciones MIT y de marca, y la preparación de la primera iteración. Basarse en los documentos locales de referencia sin afirmar que la release o los artefactos privados sean públicos. Presentar la primera iteración real de Sencif Web y enlazar la intención, el plan, las tareas y la validación con su estado de acceso claramente indicado.

### T-002 — Integrar la guía en la navegación y las portadas

**Casos de uso:** [UC-001](#uc-001), [UC-004](#uc-004).

Incorporar la página en los menús de escritorio y móvil de las páginas existentes y de las nuevas. Convertir en enlaces las tarjetas de instalación de ambas portadas. Mantener equivalentes las etiquetas, los destinos y los enlaces alternos de idioma.

### T-003 — Validar contenido, navegación y presentación

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002), [UC-003](#uc-003), [UC-004](#uc-004).

Contrastar los pasos y avisos con el README, CHANGELOG, LICENSE y TRADEMARK de la copia local; verificar que se conserva la distinción entre fuentes normativas, prerequisitos del proyecto y herramientas Sencif. Comprobar enlaces, anclas, idioma, navegación, teclado, accesibilidad básica y diseño adaptable en las ocho páginas existentes y las dos nuevas. Ejecutar los recorridos locales con Playwright CLI si está operativo y generar y validar los diagramas PlantUML y SVG de las tareas completadas.

### T-004 — Confirmar el acceso público antes de publicar el sitio

**Casos de uso:** [UC-003](#uc-003).

Antes de la publicación autorizada de la web, verificar directamente la disponibilidad del repositorio oficial, la release 1.0.0 y sus paquetes, y el acceso público a los cuatro registros seleccionados del ejemplo. Actualizar los estados y enlaces solo con evidencia de acceso. Mientras los recursos sigan pendientes, mantener este control sin marcarlo como completado ni presentar descargas como operativas.

## Criterios de éxito y comprobaciones previstas

1. La guía explica cómo incorporar Sencif en proyectos nuevos y existentes, cómo conservar el repositorio Git y cómo integrar `AGENTS.md` y `.agents/` sin sobrescribir archivos propios. Se contrastará con el README de Sencif y se revisará que los pasos no propongan inicializar otro repositorio dentro de uno existente.
2. La guía separa las herramientas necesarias para el proyecto, los requisitos generales de Sencif y las herramientas opcionales, y no atribuye dependencias de ejecución al código de la aplicación. Se contrastarán las listas con el README y con la definición tecnológica de Sencif Web.
3. La guía explica la conservación de la licencia MIT, el alcance separado de la política de marca y el tratamiento de los ejemplos SimpleCalc y `arch.puml`. Se contrastará con LICENSE, TRADEMARK y README.
4. La guía describe la selección de la primera intención y la configuración de la iteración conforme a los documentos operativos. Incluye la presentación acordada, un resumen fiel de la primera iteración real de Sencif Web y enlaces seleccionados a sus registros. Se comparará con intención, plan, tareas y validación de la iteración 1; su acceso público se dejará pendiente hasta comprobarlo.
5. El repositorio y los paquetes oficiales se identifican con su estado real; no se presenta ningún enlace privado o paquete inexistente como descarga operativa. La comprobación directa de publicación queda pendiente hasta la verificación previa al lanzamiento público.
6. Las versiones inglesa y española son semánticamente equivalentes y alcanzables desde la navegación existente. Se comprobarán `lang`, `hreflang`, selector de idioma, enlaces, navegación de teclado y presentación en anchuras móviles y de escritorio.

## AI Agent Participation

| Agent | Provider | Model | Activities | Date |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 | Revisión de fuentes, planificación, contraste con el mapa y preparación de los casos de uso y tareas | 2026-11-29 |
| Codex | OpenAI | GPT-6 | Revisión de consistencia del plan antes de continuar la ejecución | 2026-11-30 |
