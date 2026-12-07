# Plan de trabajo: Acceso al repositorio y participación de la comunidad

## Referencias y alcance

- Intención: [Acceso al repositorio y participación de la comunidad](../../intention-catalog/acceso-repositorio-comunidad/acceso-repositorio-comunidad.md).
- Requisito: [REQ-012](../../project-definition.md#req-012).

Incorporar en las cabeceras de todas las páginas públicas inglesas y españolas un botón enlazado al repositorio oficial de Sencif que muestre su contador de estrellas cuando GitHub lo proporciona. Consultar la API pública desde el navegador sin credenciales ni dependencias, reutilizar en `sessionStorage` un recuento válido durante diez minutos y no hacer sondeos. Ante datos inválidos, error de red o almacenamiento inaccesible, mantener el enlace y ocultar el contador si no hay un valor vigente.

El cambio reutiliza las doce cabeceras HTML, la hoja de estilos común y la navegación desktop/móvil. El archivo `googlea8ff73be916657da.html` es un archivo de verificación, no una página pública, y queda excluido. No se modificarán otras secciones, los enlaces de repositorio ajenos a la cabecera ni la arquitectura estática.

## Casos de uso

<a id="uc-001"></a>
### UC-001 — Abrir el repositorio y consultar su popularidad

**Actor:** persona visitante.

Desde cualquier página en inglés o español, la persona activa con ratón, teclado o tecnología de asistencia el botón GitHub de la cabecera y accede al repositorio oficial. Cuando hay un valor válido disponible, puede consultar el número de estrellas en las vistas de escritorio y móvil.

**Requisitos:** [REQ-012](../../project-definition.md#req-012).

<a id="uc-002"></a>
### UC-002 — Mantener el acceso cuando el contador no está disponible

**Actor:** persona visitante.

Al cargar una página, el navegador reutiliza el recuento de estrellas obtenido durante la sesión si tiene diez minutos o menos. Si no hay un valor vigente consulta una vez la API. Cuando no puede obtener un recuento válido y tampoco existe caché vigente, oculta solo el contador y conserva el enlace funcional.

**Requisitos:** [REQ-012](../../project-definition.md#req-012).

## Tareas

### T-001 — Incorporar el botón bilingüe y su contador de estrellas

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002).

Actualizar las doce cabeceras HTML para que sus enlaces oficiales contengan el contador inicialmente oculto y una etiqueta accesible en el idioma de la página. Añadir un script compartido que lea y valide la caché de sesión, consulte `https://api.github.com/repos/Sencif/Sencif` solo cuando no exista caché vigente, actualice el contador y no muestre errores ni cifras ficticias. Añadir estilos para integrar el botón en la navegación desktop y móvil y conservar el foco visible.

### T-002 — Verificar consulta, caché, fallo y presentación

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002).

Comprobar el inventario bilingüe, el destino del enlace, el estado dinámico, la reutilización de caché vigente, la consulta cuando falta o caduca la caché, la ausencia de sondeo, la respuesta inválida y el fallo de red. Revisar la presentación y el acceso por teclado en escritorio y móvil, ejecutar las regresiones HTML/SEO y generar los diagramas PlantUML y SVG de ambas tareas.

## Criterios de éxito y comprobaciones

1. Las doce páginas públicas incluyen en la cabecera el enlace oficial `https://github.com/Sencif/Sencif`, comprobado mediante inventario HTML y navegador.
2. Con JavaScript activo, el botón muestra únicamente el número válido de estrellas recibido de la API pública, sin autenticación, credenciales ni dependencias, comprobado con respuesta interceptada y respuesta pública cuando esté disponible.
3. La caché de sesión de diez minutos se reutiliza sin una nueva solicitud; sin valor vigente se realiza una única consulta inicial y no hay solicitudes periódicas. Se comprobarán valores recientes, ausentes y caducados y el número de solicitudes.
4. Con error de red, respuesta inválida o almacenamiento no disponible y sin caché vigente, el contador permanece oculto, no se presenta error o cifra inventada y el enlace oficial sigue operativo; se comprobará con escenarios controlados.
5. El botón conserva el diseño, foco visible y uso por teclado en escritorio y móvil, revisados en navegador en ambos tamaños.
6. La etiqueta del contador y el botón resultan comprensibles en inglés y español, revisados en las dos versiones.
7. El cambio no introduce errores en el inventario de páginas, enlaces, recursos o estructura SEO, comprobado con las pruebas del repositorio.

## AI Agent Participation

| Agente | Proveedor | Modelo | Actividades | Fecha |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 (variante exacta desconocida) | Lectura de la intención y requisitos, consulta del mapa y el código relacionado; preparación del plan, casos de uso y tareas. | 2026-12-07 |
