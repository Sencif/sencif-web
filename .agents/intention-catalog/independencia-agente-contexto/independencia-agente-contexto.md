# Intention: Independencia del agente y del contexto conversacional

## 1. Intención

Explicar a desarrolladores y equipos de ingeniería cómo Sencif permite continuar el desarrollo de un mismo proyecto con distintos agentes de IA y entre sesiones conversacionales independientes. La guía mostrará cómo se recupera el contexto pertinente consultando selectivamente los documentos versionados del proyecto, el código fuente y las pruebas. Ambos principios tendrán presencia destacada en la página principal y se desarrollarán con ejemplos y diagramas en las páginas especializadas cuya responsabilidad corresponda. Esta intención aborda íntegramente [REQ-009](../../project-definition.md#req-009).

## 2. Contexto del dominio

- **Independencia del agente:** el trabajo puede continuar con otros agentes, modelos o proveedores cuando tengan las capacidades necesarias para interpretar y ejecutar las instrucciones del framework. Esto es distinto de la independencia respecto a la tecnología usada para construir el proyecto.
- **Independencia del contexto conversacional:** no es necesario conservar las conversaciones anteriores para dar continuidad al trabajo. El contexto relevante se obtiene de los artefactos versionados junto al código fuente, según la actividad. Los hechos o decisiones que no se documenten no se recuperan automáticamente.
- Para continuar una actividad pueden consultarse la definición global, las intenciones, los planes, las tareas, las validaciones, el mapa de código, el código fuente y las pruebas. No todas las actividades requieren cargar todos esos artefactos.
- La explicación sobre independencia del agente se integrará en la guía del [ciclo de trabajo](../../../docs/how-it-works.html), donde ya se explican las etapas y responsabilidades del proceso. La explicación sobre continuidad entre sesiones y consulta selectiva del contexto se integrará en la guía de [estructura documental](../../../docs/structure.html). La página principal destacará ambos principios y enlazará con esas secciones especializadas.
- El ejemplo utilizará artefactos reales seleccionados del desarrollo de Sencif Web, como la relación entre REQ-004, UC-001, T-001, la guía documental implementada y su validación. Los registros del proyecto son reales; el relevo entre agentes o sesiones será ilustrativo, salvo que se disponga de evidencia documentada de un relevo efectivamente realizado.

## 3. Criterios de éxito

1. La página principal destaca ambos principios junto a los principios ya presentados e incluye acceso a sus explicaciones especializadas.
2. La guía del ciclo de trabajo explica la independencia del agente y sus condiciones; la guía de estructura documental explica cómo se continúa el trabajo entre sesiones consultando el contexto versionado.
3. El ejemplo y sus diagramas, basados en artefactos reales seleccionados de Sencif Web, muestran cómo un proyecto puede continuar entre agentes y sesiones distintos mediante la consulta selectiva de la definición global, intenciones, planes, tareas, validaciones, mapa de código, código fuente y pruebas pertinentes.
4. Se distingue explícitamente la autenticidad de los documentos del proyecto del carácter ilustrativo del relevo entre agentes o sesiones cuando no haya evidencia de que dicho relevo ocurriera.
5. El contenido deja claro que la continuidad requiere recuperar el contexto pertinente y que no se obtienen automáticamente hechos o decisiones que no estén documentados.
6. La independencia del agente queda condicionada a las capacidades necesarias para trabajar con Sencif. El contenido no promete compatibilidad universal, capacidades equivalentes ni resultados idénticos entre agentes.
7. Las páginas y diagramas están disponibles en ambos idiomas con equivalencia semántica, enlaces a las secciones equivalentes y navegación accesible desde la página principal.

## 4. Validación

- Contrastar el texto y los diagramas con [REQ-009](../../project-definition.md#req-009) y con los conceptos de independencia del agente y del contexto definidos allí.
- Seguir el escenario representado y comprobar que identifica los artefactos consultados en cada etapa, distingue una sesión anterior de los registros del proyecto y no implica acceso a información no documentada.
- Contrastar los artefactos reales citados con sus planes, tareas, validaciones, mapa de código, código fuente y pruebas disponibles. Comprobar que el cambio de agente o sesión no se presenta como un hecho observado si no hay evidencia que lo respalde.
- Revisar que las afirmaciones sobre agentes, modelos y proveedores estén condicionadas a sus capacidades y que los ejemplos distingan los registros reales del escenario ilustrativo.
- Comparar las versiones inglesa y española, sus metadatos, enlaces entre idiomas, acceso desde la página principal y coherencia de sus diagramas.
- Comprobar las páginas afectadas en escritorio y móvil, incluidos enlaces, navegación por teclado, foco visible, recursos y ausencia de desbordamiento horizontal, de acuerdo con la estrategia de validación global del proyecto.

## 5. Restricciones

- Mantener el sitio estático y bilingüe, con documentos HTML independientes por idioma, recursos compartidos y sin frameworks de frontend ni dependencias de ejecución adicionales, conforme a la [arquitectura global](../../project-definition.md#6-arquitectura).
- Mantener la presentación de la página principal alineada con los mockups aprobados y adaptar los cambios a ambos idiomas.
- Integrar la independencia del agente en la guía del ciclo de trabajo y la independencia del contexto conversacional en la guía de estructura documental. La página principal enlazará con ambas explicaciones; esta intención no añade una página especializada nueva.
- Limitar esta intención a REQ-009. Explicar las relaciones con el ciclo y la estructura documental sin sustituir sus guías ni modificar los documentos normativos de Sencif.
- Seleccionar expresamente los artefactos que se enlacen o publiquen; no exponer automáticamente la carpeta `.agents` completa en la raíz pública del sitio.
- Identificar como ilustrativo cualquier relevo de agente o sesión que no esté respaldado por registros reales. No presentar documentos reales como evidencia de un relevo que no haya sido documentado.

## 6. Consideraciones éticas

Una explicación exagerada podría crear expectativas incorrectas sobre la compatibilidad de los agentes o sobre la memoria conversacional. El contenido debe comunicar las condiciones de capacidad, la necesidad de consultar el contexto pertinente y el límite de la información no documentada. Debe separar los registros reales de Sencif Web de la situación hipotética del relevo entre agentes o sesiones y publicar únicamente artefactos seleccionados, sin revelar material interno, datos personales ni secretos.