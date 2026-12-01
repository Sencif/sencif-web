# Intención: Instalación y primeros pasos con Sencif

## 1. Intención

Facilitar a desarrolladores y equipos de ingeniería la incorporación de Sencif a proyectos nuevos o existentes y el inicio de su primera iteración. La guía explicará cómo conservar el repositorio Git del proyecto, distinguir los prerrequisitos de las herramientas opcionales, adaptar o retirar los ejemplos, respetar la licencia y la política de marca, y configurar la primera intención y la iteración.

Esta intención aborda [REQ-003](../../project-definition.md#req-003).

La guía tomará el repositorio oficial de Sencif como fuente de incorporación y describirá el procedimiento para el estado previsto en que esté disponible públicamente. Si no se puede consultar el repositorio en GitHub, se utilizará la copia local situada en `../Sencif` respecto a la raíz de este repositorio (carpeta hermana de `Sencif-web`). La copia local servirá como fuente documental, pero no acreditará que el repositorio ni sus recursos sean públicamente accesibles; antes de publicar la web se comprobará por separado la accesibilidad de los enlaces anunciados.

La versión de referencia acordada es la primera release oficial de Sencif, publicada en GitHub con la etiqueta `v1.0.0` ([release](https://github.com/Sencif/Sencif/releases/tag/v1.0.0)). La copia local `../Sencif` está limpia y su etiqueta `v1.0.0` apunta al mismo commit que la etiqueta oficial (`0b55ed9d039d7f3e22cc40b056372d04f78b74f5`), por lo que corresponde al contenido de esa release. La release no tiene assets adjuntos; GitHub ofrece los archivos fuente ZIP y TAR del tag. Los pasos concretos deberán contrastarse con las fuentes fijadas en esa versión.

El recorrido incluirá un ejemplo completo de una primera intención y la iteración asociada.
Al inicio del ejemplo, la guía hará constar: «La propia web de Sencif ha sido diseñada con Sencif. El ejemplo que se presenta a continuación corresponde a la primera iteración real de Sencif Web».
El ejemplo se basará en la intención real [Portada bilingüe de Sencif](../portada-bilingue/portada-bilingue.md) y en los registros de la iteración 1: [plan](../../iterations/iteration-1/portada-bilingue.plan.md), [tareas](../../iterations/iteration-1/portada-bilingue.tasks.md) e [informe de validación](../../iterations/iteration-1/portada-bilingue.validation.md).

## 2. Contexto del dominio

- Sencif es un framework ligero de desarrollo de software dirigido por intenciones e iteraciones asistidas por agentes de IA.
- La incorporación puede hacerse en un proyecto nuevo o en uno existente. En el segundo caso, debe conservarse su repositorio Git.
- Los prerrequisitos del proyecto y las herramientas utilizadas para ejecutar el procedimiento de Sencif son categorías distintas; la guía debe identificar cuáles son reales para la versión 1.0.0 y cuáles son opcionales.
- La distribución de Sencif puede incluir licencia, política de marca y ejemplos que deban conservarse, adaptarse o retirarse al integrarla.
- El procedimiento se basará en el repositorio oficial. Si no se puede consultar en GitHub, se consultará su copia local en `../Sencif` respecto a la raíz de `Sencif-web` (carpeta hermana). La presencia de esa copia no demuestra disponibilidad pública. Las releases se enlazarán cuando estén publicadas y la disponibilidad efectiva de los recursos se comprobará antes de presentar los enlaces como operativos.
- La primera iteración real de Sencif Web corresponde a la intención de crear la portada bilingüe. Sus registros incluyen intención, plan, tareas y validación.

## 3. Criterios de éxito

1. La guía explica cómo incorporar Sencif a un proyecto nuevo y a uno existente, indicando cómo conservar el repositorio Git existente.
2. La guía identifica los prerrequisitos reales y las herramientas opcionales para el procedimiento de Sencif 1.0.0, y diferencia estos de las dependencias de ejecución del proyecto. Si GitHub no está disponible, consulta la copia local `../Sencif` y comprueba la correspondencia de las fuentes consultadas con la versión 1.0.0 antes de atribuirle esos pasos.
3. La guía explica qué hacer con la licencia, la política de marca y los ejemplos incluidos en la distribución, de acuerdo con sus fuentes vigentes.
4. La guía describe cómo preparar la primera intención y configurar la primera iteración sin inventar comandos ni pasos que no estén respaldados por las instrucciones de Sencif. Incluye un ejemplo completo basado en la primera iteración real de Sencif Web, precedido por la presentación acordada y enlazado a los registros seleccionados.
5. La guía enlaza el repositorio oficial y la release `v1.0.0`, explica que no hay assets adicionales adjuntos y ofrece los archivos fuente ZIP/TAR de GitHub como descargas de esa versión. Antes de publicar la web, los recursos enlazados como operativos son accesibles; los que sigan pendientes se identifican como tales o se omiten. Consultar una copia local no se presenta como prueba de disponibilidad pública.
6. El contenido está disponible en inglés y español, con equivalencia semántica, y se puede localizar mediante la navegación del sitio.

## 4. Validación

- Contrastar cada procedimiento y cada prerrequisito con la distribución y documentación oficiales de Sencif 1.0.0; registrar la release o revisión consultada. Si GitHub no está disponible, consultar la copia local `../Sencif` respecto a la raíz de `Sencif-web` y comprobar si sus fuentes corresponden a la versión 1.0.0.
- Revisar los escenarios de incorporación a un proyecto nuevo y a uno existente, comprobando que el segundo conserva el repositorio Git y que los pasos no proponen sobrescribirlo.
- Contrastar el ejemplo con la intención Portada bilingüe de Sencif y con el plan, las tareas y la validación de la iteración 1; comprobar que la presentación inicial identifica fielmente el origen del ejemplo.
- Verificar que los enlaces a los registros seleccionados funcionan y que están disponibles para el público antes de publicar la web.
- Verificar las herramientas opcionales y las dependencias del proyecto frente a las instrucciones y artefactos de distribución pertinentes.
- Contrastar las indicaciones sobre licencia, marca y ejemplos con las fuentes oficiales correspondientes.
- Comprobar que el repositorio oficial, la página de la release `v1.0.0` y los archivos fuente ZIP/TAR sean públicamente accesibles y que los enlaces anunciados funcionen antes de presentar la web como publicada; confirmar que ningún recurso pendiente se presenta como descarga operativa.
- Comparar las versiones inglesa y española y comprobar sus metadatos, navegación, enlaces y presentación adaptable conforme a la estrategia global del proyecto.

## 5. Restricciones

- Mantener la web estática y bilingüe, con documentos HTML independientes por idioma y recursos compartidos, conforme a la arquitectura global.
- Limitar esta intención a la descarga, incorporación y primeros pasos de Sencif comprendidos por REQ-003; no añadir dependencias de ejecución a la web.
- Basar las instrucciones en la distribución y documentación oficiales de Sencif 1.0.0. No inventar pasos, requisitos, comandos ni enlaces de descarga.
- Conservar el repositorio Git del proyecto existente y seguir la licencia y la política de marca de Sencif.
- Redactar los pasos de incorporación desde el repositorio oficial para el estado público previsto, sin afirmar que un recurso ya está disponible antes de verificarlo para la publicación.
- Si el repositorio oficial no está disponible en GitHub, utilizar como fuente documental la copia local `../Sencif`, carpeta hermana de `Sencif-web`; comprobar por separado la accesibilidad pública de los enlaces antes de anunciarlos como operativos.
- Identificar como pendientes u omitir los paquetes oficiales que todavía no estén publicados o no sean accesibles públicamente.
- Usar la primera iteración real de Sencif Web como ejemplo; enlazar solo los artefactos seleccionados expresamente y disponibles para su publicación.

## 6. Consideraciones éticas

Un procedimiento impreciso podría causar pérdida de historial en un proyecto existente o llevar a los visitantes a un repositorio o paquete al que no pueden acceder. La guía debe dejar claro qué pasos preservan el repositorio y cuál es el estado comprobado de cada recurso de distribución. Las instrucciones sobre licencia, marca y ejemplos deben corresponder a sus fuentes oficiales. El ejemplo real debe reflejar los registros de la primera iteración sin sugerir que toda la web esté terminada o publicada.
