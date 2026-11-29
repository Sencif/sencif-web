# Plan de trabajo: Ciclo de trabajo de Sencif

## Referencias y alcance

- Intención: [Ciclo de trabajo de Sencif](../../intention-catalog/ciclo-de-trabajo-sencif/ciclo-de-trabajo-sencif.md).
- Definición global: REQ-002, en [project-definition.md](../../project-definition.md).
- Procedimiento operativo: [index.md](../../index.md).

Esta iteración incorporará una guía especializada sobre el flujo completo de trabajo con Sencif en inglés y español. Explicará la definición del proyecto como orientación transversal, la selección de la intención, la configuración de la iteración, la consulta del mapa existente, la planificación, la implementación, las pruebas, la validación y la actualización del mapa. Incluirá los dos modos controlados por `first-work-plan`, las ramas de revisión previa del plan, el papel de `approved-plan`, las responsabilidades humanas y del agente, y ejemplos de configuración expresamente ilustrativos.

La guía identificará la base documental consultada: las instrucciones operativas y la definición global de este proyecto en la revisión `2260dfa` de Sencif Web, revisadas el 29 de noviembre de 2026. La revisión identifica la documentación usada para esta explicación; no se presenta como una versión publicada del framework. No hay una release de Sencif seleccionada en este proyecto.

## Reutilización y punto de partida

El [mapa acumulado](../code-map.md) ya existe. No contiene todavía trazabilidad para REQ-002, por lo que no hay código previo de esta funcionalidad que reutilizar. La implementación reutilizará la navegación, la identidad visual, la hoja de estilos compartida, el selector de idioma que conserva fragmentos y los recursos de marca de las dos portadas existentes. Se mantendrán las páginas HTML independientes, CSS nativo y JavaScript existente; no se añadirán dependencias de ejecución.

## Casos de uso

<a id="uc-001"></a>
### UC-001 — Comprender las etapas del ciclo y la trazabilidad

**Actor:** persona visitante.

La persona consulta una guía bilingüe que ordena las etapas desde la definición del proyecto y la intención hasta la validación y la actualización del mapa acumulado. Entiende que el mapa permite localizar y reutilizar elementos ya implementados y trazados.

**Requisito:** REQ-002.

<a id="uc-002"></a>
### UC-002 — Entender los modos de ejecución y las responsabilidades

**Actor:** persona visitante.

La persona distingue el modo con revisión previa (`first-work-plan=true`) de la ejecución continua (`first-work-plan=false`), comprende las ramas de creación, actualización y aprobación de un plan, y sabe que `approved-plan` no impone una pausa en ejecución continua. Los ejemplos y diagramas distinguen las acciones del agente de las decisiones de la persona usuaria.

**Requisito:** REQ-002.

<a id="uc-003"></a>
### UC-003 — Acceder a la guía en el idioma elegido

**Actor:** persona visitante.

Desde la portada, la persona abre la explicación en su idioma y puede cambiar a la página equivalente en la otra lengua sin perder la sección consultada.

**Requisito:** REQ-002.

## Tareas propuestas

### T-001 — Crear la guía bilingüe del flujo de trabajo

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002).

Crear las páginas estáticas inglesa y española con las etapas del flujo, la guía transversal de `project-definition.md`, la referencia operativa de `index.md`, las dos rutas de planificación, las responsabilidades humanas y del agente, la reutilización del mapa y ejemplos de `current.conf` marcados como ilustrativos. Incluir diagramas legibles y responsivos. Identificar la revisión documental consultada y aclarar que no se ha fijado una release del framework.

### T-002 — Integrar la navegación y la presentación de la guía

**Casos de uso:** [UC-002](#uc-002), [UC-003](#uc-003).

Enlazar la guía desde la navegación de escritorio y móvil y desde la tarjeta correspondiente de ambas portadas. Reutilizar los estilos y el selector de idioma actuales, enlazar las páginas equivalentes y adaptar los diagramas, ejemplos y bloques de contenido a escritorio y móvil, con foco visible y sin desbordamiento horizontal.

### T-003 — Validar la guía, los modos y la regresión bilingüe

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002), [UC-003](#uc-003).

Contrastar el contenido con REQ-002, `.agents/index.md` y `.agents/project-definition.md`; recorrer ambas ramas de configuración y verificar las condiciones de parada y continuación, los ejemplos y la distinción de responsabilidades. Comprobar equivalencia semántica entre idiomas, navegación desde las portadas, enlaces, metadatos, cambio de idioma con fragmento, accesibilidad básica y diseño adaptable en los escenarios existentes. Usar Playwright CLI después de verificar el entorno. Registrar las limitaciones de navegadores y las comprobaciones no ejecutadas.

## Criterios de éxito y comprobaciones previstas

1. La guía presenta en orden el ciclo completo e indica que el mapa existente permite identificar código para su posible reutilización. Se contrastarán las secciones con REQ-002 y las instrucciones operativas.
2. `project-definition.md` figura como orientación transversal; `index.md` se identifica como fuente de las instrucciones operativas. Se revisarán el contenido y el diagrama del ciclo.
3. Se describen correctamente `first-work-plan=true` y `first-work-plan=false`, incluidas las ramas aplicables a un plan inexistente, un plan pendiente de aprobación y un plan aprobado. Se comprobará que la explicación no trata `approved-plan` como una barrera de la ejecución continua.
4. Los diagramas y ejemplos distinguen las decisiones de la persona usuaria del trabajo del agente y se identifican como explicativos o ilustrativos. Se revisarán frente a los documentos de referencia.
5. El contenido está disponible en inglés y español, las páginas enlazan con su equivalente y ambas son accesibles desde la navegación de escritorio y móvil. Se recorrerán las rutas y los enlaces de idioma.
6. La guía declara la revisión documental usada y evita atribuirla a una release publicada de Sencif. Se comprobará la referencia junto con las revisiones de los documentos consultados.
7. Las dos páginas y sus recursos cargan sin enlaces internos rotos ni desplazamiento horizontal involuntario en anchos de escritorio y móvil. Playwright comprobará el contenido, los enlaces, la interacción y las anchuras relevantes; se registrarán las limitaciones de navegador.
