# Intención: Estructura documental de Sencif

## 1. Intención

Explicar a desarrolladores y equipos de ingeniería cómo se organiza la documentación de Sencif, qué función cumple cada documento principal y cómo se relacionan para mantener la trazabilidad del trabajo. La guía ayudará a las personas visitantes a orientarse entre las instrucciones del agente, la definición del proyecto, el catálogo de intenciones y los registros de cada iteración, sin tener que reconstruir esas relaciones por su cuenta.

Esta intención desarrolla REQ-004 de la [definición global del proyecto](../../project-definition.md#req-004).

## 2. Contexto del dominio

- `AGENTS.md` y `.agents/index.md` proporcionan el punto de entrada y las instrucciones operativas que rigen el trabajo del agente en un proyecto Sencif.
- La definición del proyecto establece el propósito, los requisitos y las directrices transversales del proyecto. El catálogo contiene las intenciones que describen los resultados deseados.
- La configuración de la iteración y sus documentos registran el trabajo planificado y realizado. Entre ellos se encuentran `*.plan.md`, `*.tasks.md`, `*.validation.md`, los artefactos de las tareas y el mapa de código acumulado.
- La trazabilidad relaciona requisito (`REQ-XXX`), caso de uso (`UC-XXX`), tarea (`T-XXX`) y código asociado. Los enlaces navegables permiten seguir esa relación entre documentos y elementos implementados.
- Los diagramas de componentes y secuencia documentan los elementos y las interacciones correspondientes a las tareas completadas, conforme a las instrucciones operativas aplicables.
- La guía utilizará ejemplos representativos para explicar estas relaciones, sin sustituir ni reproducir innecesariamente la documentación normativa.
- La fuente será la documentación disponible en este repositorio, incluidos sus documentos operativos y de proyecto, plantillas, skills y registros de iteración pertinentes. La guía identificará la revisión y la fecha consultadas y no atribuirá el contenido a una release de Sencif que no se haya confirmado.

## 3. Criterios de éxito

1. La guía explica la finalidad y las relaciones de `AGENTS.md`, `.agents`, la definición del proyecto, el catálogo de intenciones, la configuración de iteraciones, sus documentos y el mapa de código, de acuerdo con la documentación disponible en este repositorio.
2. Los ejemplos muestran cómo se relacionan `*.plan.md`, `*.tasks.md`, `*.validation.md`, los artefactos de tareas y `code-map.md`, e identifican los ejemplos como ilustrativos o como registros reales según corresponda.
3. La trazabilidad requisito (`REQ-XXX`) → caso de uso (`UC-XXX`) → tarea (`T-XXX`) → código asociado queda explicada mediante enlaces directos y navegables a los documentos y anclas correspondientes.
4. La guía explica la función de los diagramas de componentes y secuencia asociados a las tareas completadas, sin atribuir elementos o interacciones que no aparezcan en los artefactos de referencia.
5. El contenido está disponible en inglés y español con equivalencia semántica; las páginas equivalentes se enlazan entre sí y se puede acceder a la guía desde la navegación del sitio.

## 4. Validación

- Contrastar las descripciones y relaciones documentales con los documentos operativos y de proyecto, plantillas, skills y ejemplos pertinentes disponibles en este repositorio. Comprobar que la jerarquía normativa se representa correctamente y registrar la revisión y la fecha consultadas.
- Seguir los enlaces de los ejemplos para verificar que llevan a los documentos y anclas correspondientes. Comparar el mapa con los planes, tareas, validaciones y diagramas citados.
- Revisar los diagramas y ejemplos contra sus fuentes para confirmar que son representativos y que distinguen los registros reales de los ejemplos explicativos.
- Comparar las páginas inglesa y española para verificar equivalencia semántica, navegación entre idiomas, metadatos y acceso desde la navegación existente.
- Comprobar las rutas, enlaces internos, presentación adaptable y navegación por teclado en los tamaños de pantalla pertinentes, según las reglas globales del proyecto.

## 5. Restricciones

- Mantener el sitio estático y bilingüe conforme a la [arquitectura global](../../project-definition.md#6-arquitectura): páginas HTML independientes por idioma, recursos compartidos y sin frameworks de frontend ni dependencias de ejecución adicionales.
- Limitar la guía a explicar la estructura documental y la trazabilidad definidas por REQ-004. No reescribir los documentos normativos ni duplicar su contenido completo.
- Describir únicamente comportamientos, archivos y relaciones que existan en la documentación disponible en este repositorio. No inventar archivos, identificadores ni estados de implementación, ni presentar la fuente como una release no confirmada de Sencif.
- Seleccionar explícitamente los artefactos que se enlacen o publiquen como ejemplos; no exponer automáticamente la carpeta `.agents` completa en la raíz pública del sitio.

## 6. Consideraciones éticas

Una explicación imprecisa sobre la autoridad de los documentos o el orden de la trazabilidad puede llevar a las personas visitantes a seguir instrucciones incorrectas. La guía deberá identificar su fuente documental y distinguir los ejemplos ilustrativos de los registros reales. Los ejemplos públicos no deberán revelar datos personales, secretos ni contenido interno que no se haya seleccionado para su publicación.
