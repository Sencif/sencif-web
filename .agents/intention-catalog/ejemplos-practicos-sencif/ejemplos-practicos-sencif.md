# Intención: Ejemplos prácticos de Sencif

## 1. Intención

Crear una sección bilingüe de ejemplos prácticos que ayude a desarrolladores y equipos de ingeniería a comprender cómo se relacionan una intención, su plan, las tareas, la validación y el código implementado. La sección incluirá una traza real del desarrollo de Sencif Web, con enlaces a los artefactos públicos seleccionados, y ejemplos adicionales claramente rotulados como ilustrativos. Desarrolla [REQ-006](../../project-definition.md#req-006) y se ajusta a la equivalencia bilingüe de [REQ-007](../../project-definition.md#req-007).

## 2. Contexto del dominio

- Una intención describe el resultado deseado; el plan organiza casos de uso y tareas; las tareas registran el trabajo implementado; la validación relaciona los criterios con las comprobaciones y sus resultados; el código y sus pruebas aportan evidencia técnica asociada.
- Los ejemplos pueden combinar extractos de registros reales con explicaciones didácticas. La guía debe identificar cuál es cuál y conservar el estado documentado de cada resultado.
- Los ejemplos adicionales a la traza real serán ilustrativos; no se presentarán como funcionalidades, tareas o resultados implementados en Sencif Web.
- La traza real principal será la primera iteración de Sencif Web, “Portada bilingüe de Sencif”: [intención](../portada-bilingue/portada-bilingue.md), [plan](../../iterations/iteration-1/portada-bilingue.plan.md), [tareas T-001 a T-003](../../iterations/iteration-1/portada-bilingue.tasks.md), [informe de validación](../../iterations/iteration-1/portada-bilingue.validation.md), [mapa acumulado](../../iterations/code-map.md) y páginas fuente [inglesa](../../../docs/index.html), [española](../../../docs/es/index.html), [estilos compartidos](../../../docs/assets/site.css) y [selector de idioma](../../../docs/assets/language-switcher.js).
- El informe local de la iteración registra siete criterios cumplidos en los escenarios comprobados el 29 de noviembre de 2026. La guía conservará los límites de esa evidencia y no la presentará como validación de la versión publicada.
- El repositorio y los registros seleccionados se abrieron en GitHub sin credenciales. La [validación de la iteración 7](../../iterations/iteration-7/ejemplos-practicos-sencif.validation.md) documenta la comprobación y el antecedente de respuestas 404.

## 3. Criterios de éxito

1. La sección presenta ejemplos prácticos que permiten seguir la relación entre una intención, el plan, sus tareas, la validación y el código asociado.
2. Al menos una traza real de Sencif Web enlaza con la intención, el plan, las tareas, la validación y los elementos de código seleccionados; los enlaces corresponden a artefactos públicos accesibles cuando se dé por satisfecha esta intención.
3. La guía identifica claramente qué registros y resultados son reales, cuáles son ilustrativos y qué comprobaciones se ejecutaron; no presenta resultados pendientes o no verificados como hechos.
4. Los contenidos en inglés y español son semánticamente equivalentes, y las páginas equivalentes están enlazadas entre sí y accesibles desde la navegación del sitio.
5. Los ejemplos adicionales están identificados expresamente como ilustrativos y no se confunden con los registros o resultados reales de Sencif Web.

## 4. Validación

- Contrastar la explicación del flujo con la definición global y con los registros reales seleccionados. Seguir la traza desde la intención hasta el código y comprobar que cada vínculo lleva al documento o elemento indicado.
- Comprobar el acceso público en GitHub a los artefactos enlazados antes de considerar cumplido el criterio 2; registrar cualquier enlace no disponible sin declararlo verificado.
- Comparar las versiones inglesa y española para verificar equivalencia semántica, enlaces entre idiomas, anclas y acceso desde la navegación.
- Revisar que las etiquetas de ejemplo real e ilustrativo coinciden con la evidencia y que la guía no atribuye validaciones o resultados que los registros no documenten.

## 5. Restricciones

- Mantener el sitio estático y bilingüe conforme a la tecnología y arquitectura globales, sin añadir dependencias de ejecución a la web.
- Limitar esta intención a ejemplos prácticos de Sencif. No duplicar las instrucciones de instalación ni sustituir las guías existentes sobre el ciclo de trabajo, la estructura documental o las skills.
- Seleccionar explícitamente los documentos y elementos de código que se enlacen; no exponer automáticamente el catálogo ni los artefactos internos completos.
- Las descargas ZIP/TAR corresponden exclusivamente a la release `v1.0.0` del framework Sencif. Para Sencif Web, el único requisito de disponibilidad pública es el acceso a su repositorio y a los registros seleccionados. Las releases y los enlaces de descarga de Sencif Web quedan fuera del alcance de esta intención.

## 6. Consideraciones éticas

Los documentos publicados como evidencia pueden contener información interna. Se enlazarán únicamente los artefactos seleccionados y se comprobará que no exponen secretos ni datos personales que no deban publicarse. La guía distinguirá la evidencia real de las explicaciones ilustrativas para evitar atribuir resultados no verificados a Sencif Web o al framework.
