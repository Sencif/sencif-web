# Intención: Ciclo de trabajo de Sencif

## 1. Intención

Explicar con claridad cómo se trabaja con Sencif, desde la definición del proyecto y la selección de una intención hasta la implementación, validación y actualización del mapa de código. La guía ayudará a desarrolladores y equipos de ingeniería a comprender el proceso, reutilizar el código que ya está trazado y distinguir las decisiones de la persona usuaria del trabajo del agente. Cubre REQ-002 de la [definición global](../../project-definition.md).

## 2. Contexto del dominio

- Sencif es un framework ligero de desarrollo de software dirigido por intenciones, con agentes de IA, trabajo incremental y trazabilidad basada en documentos versionados.
- La definición del proyecto (`project-definition.md`) orienta transversalmente las intenciones y las iteraciones; no es una fase del ciclo. [`index.md`](../../index.md) contiene las instrucciones operativas vigentes aplicables a este proyecto.
- El ciclo descrito por REQ-002 incluye definir el proyecto, seleccionar la intención, configurar la iteración, planificar, implementar, probar, validar y actualizar el mapa de código. El mapa permite identificar código relacionado que puede reutilizarse.
- `first-work-plan=true` indica el modo con revisión y aprobación previa del plan; `first-work-plan=false` indica ejecución continua. `approved-plan` refleja la decisión de la persona usuaria en el modo de revisión previa y no convierte la aprobación en un requisito de ambos modos.
- La guía se basará en la documentación vigente de Sencif al redactarse y revisarse; no se fija una release concreta. La versión o revisión efectivamente consultada se identificará al preparar el contenido.

## 3. Criterios de éxito

1. La guía explica, en el orden adecuado, el ciclo completo descrito por REQ-002 e incluye la consulta y reutilización de código identificado en el mapa existente.
2. La definición del proyecto aparece como orientación transversal, diferenciada de las instrucciones operativas de `index.md`.
3. Se explican ambos modos de ejecución y el papel de `first-work-plan` y `approved-plan` sin dar a entender que la aprobación previa es obligatoria en ejecución continua.
4. Diagramas y ejemplos documentales distinguen las acciones del agente de las decisiones que corresponden a la persona usuaria y representan el proceso descrito.
5. La versión inglesa y la española presentan contenido equivalente y ambas quedan accesibles desde la navegación del sitio.

## 4. Validación

- Contrastar las etapas, las reglas de los dos modos y los ejemplos con REQ-002, las instrucciones operativas vigentes de Sencif y la documentación global del proyecto. Identificar en la guía la versión o revisión efectivamente consultada.
- Revisar que los diagramas y ejemplos reflejen el flujo y las responsabilidades descritas, incluida la reutilización del mapa, sin presentar ejemplos como resultados implementados si son ilustrativos.
- Comparar las versiones inglesa y española para verificar equivalencia semántica, enlaces entre idiomas y acceso a la guía desde el sitio.
- Comprobar los criterios en los escenarios de revisión previa del plan y de ejecución continua; verificar en cada uno la explicación de `approved-plan`.

## 5. Restricciones

- Mantener la web estática y bilingüe conforme a la [arquitectura global](../../project-definition.md#6-arquitectura): páginas HTML independientes por idioma, estilos y recursos compartidos, sin frameworks de frontend ni dependencias de ejecución adicionales.
- Limitar esta intención a explicar el funcionamiento del framework según REQ-002. No desarrollar aquí las guías especializadas de instalación, estructura documental, skills o ejemplos prácticos.
- Resumir el procedimiento para visitantes y enlazar la documentación normativa pertinente; no sustituirla ni atribuir a Sencif comportamientos que no consten en la versión descrita.
- No fijar una release concreta: mantener el contenido alineado con la documentación normativa vigente consultada para esta entrega y revisar las explicaciones si cambian sus reglas.

## 6. Consideraciones éticas

Una explicación técnica inexacta o desactualizada podría llevar a las personas visitantes a configurar mal una iteración o a confundir una decisión del agente con una decisión humana. El contenido deberá contrastarse con la documentación normativa vigente consultada para la entrega, y señalar con claridad qué partes son ilustrativas. Si cambian las reglas descritas por Sencif, habrá que revisar la guía antes de seguir presentándola como vigente.
