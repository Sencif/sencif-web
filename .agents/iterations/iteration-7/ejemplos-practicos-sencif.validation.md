# Informe de validación: Ejemplos prácticos de Sencif

## Resultado

El **1 de diciembre de 2026** se cumplieron los cinco criterios de la intención. Las guías bilingües permiten recorrer una traza real de la primera iteración de Sencif Web y un ejemplo ilustrativo de exportación CSV. Las doce rutas de GitHub de la traza respondieron HTTP 200 sin credenciales. La comprobación de acceso público permitió completar T-004.

## Criterios de éxito

1. **Relación entre intención, plan, tareas, validación y código — Cumplido.** Se contrastó la traza de [REQ-001](../../project-definition.md#req-001) con la intención, el plan, las tareas, el informe, el mapa acumulado y los archivos de la primera iteración. Se siguieron los enlaces internos de cada nodo hasta su registro correspondiente y se comprobó que la vista previa de la portada inglesa abre la página inglesa desde ambas guías.
2. **Traza real con artefactos públicos accesibles — Cumplido.** La página del repositorio, la definición, la intención, el plan, las tareas, el informe, el mapa, el directorio de diagramas y los cuatro archivos fuente respondieron HTTP 200 mediante GET sin credenciales. También se confirmaron las anclas del requisito, el caso de uso y la tarea en los Markdown públicos de `main`. [Repositorio público de Sencif Web](https://github.com/Sencif/sencif-web)
3. **Distinción entre registros reales y resultados ilustrativos — Cumplido.** La traza identifica la iteración 1 y atribuye los siete criterios cumplidos a su validación local. El informe original identifica las comprobaciones en Firefox y WebKit que quedaron pendientes. [Validación de la iteración 1](../iteration-1/portada-bilingue.validation.md)
4. **Equivalencia bilingüe y navegación — Cumplido.** Se compararon el contenido, los destinos públicos, los metadatos de idioma y las secciones de las dos guías. El navegador abrió cada guía desde el menú móvil y de escritorio de su portada y conservó `#illustrative` al cambiar de idioma en ambos sentidos.
5. **Ejemplo adicional claramente ilustrativo — Cumplido.** Ambas guías rotulan como ilustrativo el escenario de exportación CSV y presentan su intención, plan, tarea, comprobaciones y código hipotéticos.

## Comprobaciones ejecutadas

- Playwright CLI 0.1.25 con Microsoft Edge basado en Chromium. La muestra devolvió `Result: environment-ok` tras rellenar el campo y pulsar el botón.
- Las doce páginas del sitio se probaron a 320, 390 y 1440 px, con 36 combinaciones bajo la raíz o el prefijo local `/sencif-web/`. Se comprobaron idioma, ancho, enlaces de navegación, identificadores, fragmentos, recursos y ausencia de errores de carga o de consola en esos recorridos. Se abrió el menú móvil con Espacio, se siguieron todos los nodos de la traza en las dos guías y se probó el cambio bidireccional de idioma.
- PlantUML 1.2024.3 con Java y Graphviz 2.44.1 generó la muestra de entorno y los ocho SVG de T-001 a T-004. Los ocho tienen raíz XML `svg` y conservan rutas relativas que se resolvieron a archivos fuente existentes. Las secuencias de navegador reflejan que los fragmentos se aplican en el cliente.
- La revisión anterior registró 404 para el repositorio y cinco documentos. La repetición por HTTPS sin credenciales devolvió 200 para los seis destinos y el resto de rutas seleccionadas. La API de GitHub identificó el repositorio como público y `main` como rama predeterminada.

## Límites

- Firefox y WebKit quedaron sin ejecutar. La caché local de Playwright contiene Chromium.
- Las comprobaciones de accesibilidad se limitaron a semántica, enlaces y activación del menú móvil con teclado. La auditoría integral WCAG 2.2 AA quedó sin ejecutar.
- La publicación en GitHub Pages quedó fuera de esta comprobación. El acceso verificado corresponde al repositorio y a los artefactos de GitHub.

## Participación de agentes de IA

| Agente | Proveedor | Modelo | Actividades | Fecha |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 | Revisión de configuración, requisitos, intención, mapa y fuentes. Planificación, implementación y revisión de las guías bilingües y su navegación. Verificación local con Playwright, generación de diagramas, comprobación del acceso público y actualización del mapa de código | 2026-12-01 |
