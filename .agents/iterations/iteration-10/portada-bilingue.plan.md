# Plan de trabajo: Portada bilingüe de Sencif

> **Estado:** primer plan pendiente de revisión. La configuración actual indica first-work-plan=true y approved-plan=false; el valor de aprobación lo controla la persona responsable y no se modifica aquí.

## Referencias y alcance

- Intención: [Portada bilingüe de Sencif](../../intention-catalog/portada-bilingue/portada-bilingue.md).
- Definición global: [REQ-001](../../project-definition.md#req-001), [REQ-007](../../project-definition.md#req-007) y [REQ-008](../../project-definition.md#req-008).
- Referencias visuales aprobadas: [mockup de escritorio](../../resources/landing-desktop.png), [mockup móvil](../../resources/landing-mobile.png) y [guía de marca](../../resources/brand/brand.md).

La iteración aplicará la nueva composición de marca a las cabeceras de las doce páginas de contenido públicas en inglés y español. La S gráfica oficial será la inicial de Sencif, seguida por “encif” y el punto azul. Se conservará como nombre accesible completo “Sencif”. Se actualizarán las variantes vectoriales oficiales y las copias compartidas que necesiten las páginas, manteniendo intactos la geometría, las proporciones, los colores, los degradados y los cinco elementos interiores de la S.

También se actualizarán los mockups de escritorio y móvil para que reflejen la nueva composición y el estado público del repositorio. Se conservarán sus dimensiones y el resto de su contenido visual; se ajustará la guía de marca para describir la composición vigente. La página ya presenta el repositorio como público, por lo que se mantendrán sus enlaces y textos vigentes.

El incremento conservará la navegación, el selector de idioma, los enlaces y el contenido bilingüe existentes. No modificará el icono aislado ni el favicon, no añadirá páginas o dependencias y no reescribirá los documentos históricos de la iteración 1. La explicación detallada del ciclo según [REQ-002](../../project-definition.md#req-002) queda fuera del alcance.

## Reutilización y punto de partida

- El [mapa acumulado](../code-map.md) documenta las páginas de contenido, la hoja de estilos compartida y la marca reutilizada en iteraciones anteriores.
- Las doce páginas públicas actuales ya comparten la clase de marca y presentan un atributo alternativo “Sencif”: [portada inglesa](../../../docs/index.html), [funcionamiento en inglés](../../../docs/how-it-works.html), [instalación en inglés](../../../docs/installation.html), [estructura en inglés](../../../docs/structure.html), [skills en inglés](../../../docs/skills.html), [ejemplos en inglés](../../../docs/examples.html), [portada española](../../../docs/es/index.html), [funcionamiento en español](../../../docs/es/como-funciona.html), [instalación en español](../../../docs/es/instalacion.html), [estructura en español](../../../docs/es/estructura.html), [skills en español](../../../docs/es/skills.html) y [ejemplos en español](../../../docs/es/ejemplos.html). La página de comprobación de propiedad de buscadores no es una página de contenido y queda fuera del cambio de cabecera.
- La [hoja de estilos común](../../../docs/assets/site.css) ya define el ancho de la marca en los distintos tamaños; se reutilizará y solo se ajustará si la nueva composición lo requiere.
- Las variantes de origen están en [sencif-logo.svg](../../resources/brand/sencif-logo.svg) y [sencif-logo-dark.svg](../../resources/brand/sencif-logo-dark.svg). Las páginas actuales usan [la variante oscura compartida](../../../docs/assets/sencif-logo-dark.svg). No existe todavía una copia web de la variante clara.
- Los mockups actuales muestran el nombre gráfico anterior y el aviso de repositorio privado; la implementación los actualizará conservando el tamaño de lienzo y los demás elementos.

## Casos de uso

<a id="uc-001"></a>
### UC-001 — Reconocer la identidad de Sencif en todas las páginas

**Actor:** persona visitante.

Al consultar páginas públicas en inglés o español, desde escritorio o móvil, la persona reconoce la misma marca: símbolo S, texto “encif” y punto azul. Las tecnologías de asistencia reciben el nombre completo “Sencif”.

**Requisitos:** [REQ-001](../../project-definition.md#req-001), [REQ-007](../../project-definition.md#req-007).

<a id="uc-002"></a>
### UC-002 — Recorrer el sitio bilingüe y acceder a recursos públicos

**Actor:** persona visitante.

La persona conserva el acceso a la portada y a las páginas disponibles, identifica el idioma activo y puede cambiar a su equivalente. Desde la portada encuentra el repositorio oficial presentado como recurso público, sin avisos de acceso restringido.

**Requisitos:** [REQ-001](../../project-definition.md#req-001), [REQ-007](../../project-definition.md#req-007), [REQ-008](../../project-definition.md#req-008).

## Tareas propuestas

### T-001 — Actualizar los logotipos y las cabeceras bilingües

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002).

Modificar la composición del nombre en las dos variantes SVG oficiales y actualizar las copias compartidas necesarias para el sitio. Aplicar la nueva composición a las cabeceras de las doce páginas públicas, manteniendo “Sencif” como nombre accesible completo. Conservar enlaces y etiquetas de navegación; ajustar el ancho compartido de la marca solo si hace falta para mantener la composición legible en escritorio y móvil. No alterar la S gráfica ni modificar sencif-icon.svg o favicon.ico.

### T-002 — Actualizar los mockups y la guía de marca

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002).

Actualizar los mockups aprobados de escritorio y móvil para mostrar el nuevo logotipo y el repositorio público. Mantener sus dimensiones, textos y contenido visual restante. Actualizar la guía de marca para documentar la composición del símbolo como inicial, el texto “encif”, el punto azul y el nombre accesible “Sencif”. Mantener los documentos históricos de la iteración 1 sin cambios.

### T-003 — Verificar la marca, el contenido y las funciones existentes

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002).

Comparar las variantes SVG nuevas con las anteriores para comprobar que solo cambia la composición del nombre y que la S conserva exactamente su forma, proporciones, colores, degradados y cinco elementos interiores. Confirmar el nombre accesible en los SVG y en las imágenes de cabecera. Recorrer las doce páginas en ambos idiomas y revisar los enlaces, el selector de idioma, los estados de idioma, los destinos públicos, el contenido esencial sin JavaScript y la navegación por teclado. Revisar escritorio y móvil frente a los mockups, incluyendo el foco visible y la ausencia de desplazamiento horizontal involuntario. Comprobar que la portada mantiene sus contenidos y principios, que las secciones pendientes no enlazan a destinos inexistentes y que el repositorio se presenta como público. Ejecutar las comprobaciones de navegador previstas en la definición global y registrar cualquier navegador o escenario no disponible.

## Criterios de éxito y comprobaciones previstas

1. Existe una portada inglesa y otra española en las rutas previstas, con idioma declarado correctamente y contenido equivalente en significado. Se comprobarán sus documentos, etiquetas de idioma y enlaces entre versiones.
2. La portada explica qué es Sencif, a quién se dirige y sus principios fundamentales según [REQ-001](../../project-definition.md#req-001). Se contrastará el contenido bilingüe con la intención y la definición global.
3. La persona visitante identifica el idioma activo y puede cambiar a la portada equivalente desde escritorio y móvil. Se recorrerá el selector con teclado y navegador.
4. La composición y navegación se adaptan a escritorio y móvil conforme a las referencias visuales aprobadas, sin perder acceso al contenido esencial ni causar desplazamiento horizontal involuntario. Se revisarán capturas y medidas del navegador.
5. Si se muestra el resumen del ciclo, project-definition.md aparece como referencia transversal y no como fase. Se comprobarán su contenido y sus conexiones en ambas vistas.
6. Las secciones de contenidos pendientes permanecen visibles como “Próximamente” y no enlazan a destinos inexistentes. Se comprobarán los enlaces internos.
7. El enlace al repositorio oficial se presenta como público y sin avisos de acceso restringido. Se comprobarán las portadas y los mockups.
8. Las doce páginas de contenido públicas en inglés y español muestran en su cabecera la S gráfica seguida de “encif” y el punto azul, sin una S tipográfica redundante, en escritorio y móvil. Se comprobarán las imágenes usadas y sus vistas en navegador.
9. El nombre accesible completo de los SVG y de las imágenes de cabecera es “Sencif”. Se inspeccionarán los atributos SVG, alt y las etiquetas accesibles de los enlaces.
10. La S conserva exactamente su forma, proporciones, colores, degradados y cinco elementos interiores en ambas variantes; solo cambia la composición del nombre. Se compararán las geometrías SVG y sus representaciones.
11. Los mockups de escritorio y móvil muestran la composición actualizada y el repositorio público, y conservan sus dimensiones y el resto del diseño. Se compararán las imágenes antes y después.
12. La navegación, el selector de idioma, los enlaces y las funcionalidades existentes siguen operativos. Se recorrerán sus escenarios en ambas lenguas y tamaños.

## Participación de agentes de IA

| Agente | Proveedor | Modelo | Actividades | Fecha |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 (variante exacta desconocida) | Revisión de la intención, los requisitos, el mapa y el código relacionado; preparación del plan de trabajo. | 2026-12-06 |
