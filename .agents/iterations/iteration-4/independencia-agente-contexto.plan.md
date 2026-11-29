# Plan de trabajo: Independencia del agente y del contexto conversacional

## Referencias y alcance

- Intención: [Independencia del agente y del contexto conversacional](../../intention-catalog/independencia-agente-contexto/independencia-agente-contexto.md).
- Definición global: [REQ-009](../../project-definition.md#req-009).
- Recursos visuales aprobados: [mockup de escritorio](../../resources/landing-desktop.png) y [mockup móvil](../../resources/landing-mobile.png), aprobados el 28 de noviembre de 2026.
- Fecha de planificación: 29 de noviembre de 2026. El código existente se contrastó en el árbol de trabajo del proyecto.

La iteración actualizará las dos portadas para destacar ambos principios y ofrecerá acceso a sus explicaciones especializadas. La independencia del agente se integrará en las guías existentes del ciclo de trabajo; la continuidad entre sesiones se integrará en las guías de estructura documental. El ejemplo de continuidad utilizará una traza real seleccionada de la iteración 3 de Sencif Web. Se identificarán como ilustrativos los cambios de agente o sesión que no estén respaldados por registros.

El alcance se limita a REQ-009. No se añadirán páginas especializadas, dependencias de ejecución ni afirmaciones de compatibilidad universal, capacidades equivalentes o resultados idénticos.

## Reutilización y punto de partida

El [mapa acumulado](../code-map.md) no contiene todavía una rama para REQ-009. Se contrastaron las páginas existentes de portada, ciclo de trabajo y estructura documental, además de `docs/assets/site.css` y `docs/assets/language-switcher.js`. Se reutilizarán su navegación, selector de idioma con conservación del fragmento, estilos compartidos, componentes visuales y recursos de marca. Las explicaciones y diagramas divulgativos se implementarán con HTML y CSS estáticos; no requieren nuevas operaciones JavaScript.

La traza de referencia será REQ-004 → UC-001 → T-001 de la iteración 3, que relaciona la guía documental con sus páginas inglesa y española, registros de tarea y evidencias de validación. La traza y sus registros son reales; la situación en que otra sesión los consulta para continuar el proyecto será ilustrativa. La guía no dará a entender que se documentó un relevo efectivo entre agentes.

## Casos de uso

<a id="uc-001"></a>
### UC-001 — Reconocer los principios en la portada

**Actor:** persona visitante.

La persona identifica la independencia del agente y del contexto junto a los principios ya destacados en la página principal y abre sus explicaciones especializadas.

**Requisito:** [REQ-009](../../project-definition.md#req-009).

<a id="uc-002"></a>
### UC-002 — Comprender la independencia del agente

**Actor:** persona visitante.

La persona entiende que un proyecto puede continuar con agentes, modelos o proveedores distintos cuando tengan las capacidades necesarias para interpretar y ejecutar las instrucciones y tareas pertinentes. Distingue esta propiedad de la tecnología utilizada para construir el proyecto y no la interpreta como garantía de compatibilidad o resultados equivalentes.

**Requisito:** [REQ-009](../../project-definition.md#req-009).

<a id="uc-003"></a>
### UC-003 — Recuperar el contexto de una actividad entre sesiones

**Actor:** persona visitante.

La persona sigue un ejemplo que muestra cómo otra sesión puede consultar selectivamente la definición del proyecto, la intención, el plan, las tareas, la validación, el mapa, el código fuente y las pruebas o evidencias pertinentes. Comprende que la continuidad exige recuperar el contexto necesario y que lo no documentado no se recupera automáticamente.

**Requisito:** [REQ-009](../../project-definition.md#req-009).

<a id="uc-004"></a>
### UC-004 — Consultar explicaciones equivalentes en ambos idiomas

**Actor:** persona visitante.

La persona puede acceder desde la portada a las explicaciones y diagramas en inglés o español, navegar por teclado y cambiar de idioma conservando la sección cuando sea posible.

**Requisito:** [REQ-009](../../project-definition.md#req-009).

## Tareas propuestas

### T-001 — Destacar ambos principios en las portadas bilingües

**Casos de uso:** [UC-001](#uc-001), [UC-004](#uc-004).

Ajustar el encabezado principal, las tarjetas de principios y la sección ilustrativa de sesiones para que sigan los mockups aprobados. Enlazar la tarjeta de independencia del agente con la guía del ciclo y la de independencia del contexto con la guía documental. Explicar que el escenario de sesiones es ilustrativo.

### T-002 — Añadir explicaciones y diagramas a las guías existentes

**Casos de uso:** [UC-002](#uc-002), [UC-003](#uc-003), [UC-004](#uc-004).

Incorporar a las guías inglesa y española del ciclo una explicación y un diagrama de la independencia del agente, sus condiciones y sus límites. Incorporar a las guías de estructura documental una explicación y un diagrama accesible de recuperación selectiva del contexto entre sesiones. Relacionar el escenario ilustrativo con una traza real seleccionada de la iteración 3, enlazar a las páginas de código disponibles y separar los registros reales de la transferencia hipotética.

### T-003 — Validar las páginas, los diagramas y la trazabilidad

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002), [UC-003](#uc-003), [UC-004](#uc-004).

Contrastar las afirmaciones con [REQ-009](../../project-definition.md#req-009) y la intención. Comprobar equivalencia bilingüe, enlaces, navegación por teclado, metadatos, recursos, diseño adaptable, ausencia de desbordamiento y funcionamiento de las anclas. Verificar las dos explicaciones y el ejemplo con la traza REQ-004 → UC-001 → T-001, la validación, el mapa y el código existente de la guía documental. Ejecutar Playwright CLI si el entorno y Chromium están operativos; registrar por separado los navegadores o auditorías no ejecutados.

## Criterios de éxito y comprobaciones previstas

1. La página principal destaca ambos principios y da acceso directo a las dos explicaciones especializadas. Se comprobarán el contenido de ambas portadas y sus enlaces.
2. La guía del ciclo explica la independencia del agente y sus condiciones; la guía de estructura explica la continuidad mediante contexto versionado. Se revisarán ambas versiones y sus diagramas.
3. El ejemplo ilustra la consulta selectiva de los documentos y el código pertinentes, con referencias reales a registros, páginas y evidencias disponibles. Se contrastará la traza con el plan, las tareas, la validación, el mapa y el código de la iteración 3.
4. Los documentos del ejemplo se identifican como reales y el relevo hipotético se identifica como ilustrativo. Se buscarán afirmaciones de transferencia no respaldadas por los registros.
5. El contenido requiere la consulta del contexto pertinente y aclara que las decisiones no documentadas no se recuperan automáticamente. Se revisará expresamente el texto de ambas lenguas.
6. La independencia del agente está condicionada a las capacidades necesarias y no promete compatibilidad universal, capacidades equivalentes ni resultados idénticos. Se contrastarán las condiciones con REQ-009.
7. Las páginas y diagramas están disponibles en inglés y español, enlazan con sus equivalentes y se alcanzan desde la portada con navegación accesible. Se comprobarán rutas, idiomas, secciones, teclado, foco y anchuras móviles y de escritorio.
