# Intención: Skills de apoyo de Sencif

## 1. Intención

Presentar a desarrolladores y equipos de ingeniería las skills de apoyo disponibles en la versión de referencia de Sencif: para qué sirve cada una, cuándo resulta útil y cómo invocarla mediante el mecanismo que reconozca su agente. La guía aclarará que las skills son opcionales, que cada persona debe conocer el nombre y la forma de invocación que admite su agente, y que esos nombres funcionales no son comandos de terminal registrados automáticamente. También distinguirá las capacidades disponibles de las previstas para futuras versiones y diferenciará la exportación documental de `documentation` de la consulta de trazabilidad de solo lectura de `trace`. Esta intención cubre [REQ-005](../../project-definition.md#req-005).

## 2. Contexto del dominio

- Una skill es un procedimiento de apoyo para una actividad concreta. Su disponibilidad e invocación dependen del agente; no se presupone que todos los agentes ofrezcan el mismo mecanismo.
- La versión de referencia suministrada por el proyecto incluye `project-definition`, `environment`, `intention`, `documentation` y `trace`.
- `project-definition` guía la creación, consulta y modificación de la definición global; `environment` diagnostica y prepara el entorno de desarrollo; `intention` recomienda, crea, consulta y completa intenciones.
- `documentation` exporta el catálogo de requisitos y la matriz de trazabilidad en Markdown, CSV y PDF; `trace` consulta en modo de solo lectura las relaciones y el conocimiento registrado en los artefactos del proyecto.
- La guía explicará la invocación de manera general: cada persona debe saber qué nombre o sintaxis reconoce su agente. No establecerá un comando ni una forma de invocación universal.
- Los procedimientos y capacidades que se expliquen deben corresponder a los archivos de skills y documentos normativos consultados para esta guía. No consta un catálogo concreto de capacidades futuras.

## 3. Criterios de éxito

1. La guía explica el propósito y el momento de uso de cada una de las cinco skills incluidas en la versión de referencia.
2. La guía comunica que las skills son opcionales, explica que cada persona debe conocer el nombre o la sintaxis de invocación que admite su agente y no presenta las skills como comandos de terminal disponibles automáticamente ni prescribe una forma universal.
3. La guía diferencia con claridad la exportación de requisitos y trazabilidad que realiza `documentation` de la consulta de solo lectura que ofrece `trace`.
4. La guía distingue las capacidades presentes en la versión consultada de las capacidades futuras, sin atribuir a estas últimas funciones no documentadas.
5. El contenido está disponible en inglés y español con equivalencia semántica y se puede localizar mediante la navegación del sitio.

## 4. Validación

- Contrastar la finalidad, el alcance y las instrucciones descritas para las cinco skills con sus archivos versionados y las instrucciones operativas aplicables.
- Revisar que la explicación genérica de invocación atribuya el mecanismo al agente de cada persona y que no incluya sintaxis específica ni afirme una forma universal.
- Verificar expresamente que `documentation` se describe como exportación y `trace` como consulta de solo lectura.
- Revisar las afirmaciones sobre capacidades actuales y futuras frente a las fuentes consultadas; identificar como no confirmada cualquier capacidad futura que carezca de fuente.
- Comparar las versiones inglesa y española, sus enlaces, metadatos y acceso desde la navegación. Comprobar teclado y adaptación a los tamaños de pantalla pertinentes conforme a la estrategia global del proyecto.

## 5. Restricciones

- Mantener el sitio estático y bilingüe, con páginas HTML independientes por idioma y recursos compartidos, conforme a la arquitectura global.
- Limitar esta intención a presentar las skills de apoyo comprendidas por REQ-005; no implementar nuevas skills ni modificar sus procedimientos.
- Describir como disponibles las cinco skills de la versión de referencia del proyecto. Mencionar capacidades futuras solo cuando estén identificadas en fuentes autorizadas.
- No afirmar que todos los agentes soportan skills ni que los nombres funcionales son comandos de terminal. No fijar sintaxis ni ejemplos específicos de un agente; cada persona debe consultar el mecanismo que ofrece su agente.
- Seleccionar expresamente los documentos o enlaces públicos de ejemplo; no publicar automáticamente la carpeta `.agents` completa.

## 6. Consideraciones éticas

Una explicación inexacta podría llevar a visitantes a esperar funciones o mecanismos de invocación que su agente no ofrece. La guía debe presentar la invocación como dependiente del agente, distinguir capacidades disponibles de futuras y respetar la selección de documentos autorizados para publicación. No se han identificado consideraciones específicas adicionales sobre datos personales para este contenido; se aplican las reglas generales de privacidad del proyecto.
