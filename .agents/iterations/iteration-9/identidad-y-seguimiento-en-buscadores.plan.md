# Plan de trabajo: Identidad y seguimiento en buscadores

## Referencias y alcance

Intención: [Identidad y seguimiento en buscadores](../../intention-catalog/identidad-y-seguimiento-en-buscadores/identidad-y-seguimiento-en-buscadores.md). Requisitos: [REQ-010](../../project-definition.md#req-010), [REQ-011](../../project-definition.md#req-011), [REQ-007](../../project-definition.md#req-007) y [REQ-008](../../project-definition.md#req-008).

Fecha: 2026-12-02. `first-work-plan=false`: ejecución continua, sin cambiar `approved-plan`. Se preservan los cambios previos del usuario en la definición, la configuración y la intención. Los once requisitos tienen identificadores únicos y anclas explícitas coherentes inmediatamente antes de sus encabezados; existen todos los requisitos de la intención.

## Punto de partida y reutilización

Se ha leído el [mapa acumulado](../code-map.md) y contrastado sus elementos pertinentes con las doce páginas, `tests/seo.py`, `tests/test_seo.py`, `tests/public_seo.py`, `tests/browser-seo.js` y `tests/preview.py`. Se reutilizan las seis parejas HTML, sus canónicas y alternas, el sitemap y los comprobadores. Se conserva la composición aprobada de las portadas, los estilos y el selector. Se consultarán los mockups antes de modificar el contenido visible y se comprobará su adaptación en navegador.

La identidad se precisará en títulos, descripciones y presentación visible según el tema de cada página. No se incorporarán datos estructurados: la identidad puede expresarse con el HTML actual y Google no admite la función de nombre de sitio en subdirectorios. No se inventarán organizaciones, afiliaciones ni alias.

El seguimiento reside en esta iteración, fuera de `docs/`. La propiedad prevista de Google es el prefijo exacto `https://sencif.github.io/sencif-web/`; para Bing se comprobará el alcance que acepte el servicio. Se documentará la verificación por etiqueta de la portada o archivo servido en la ruta exacta indicada por el proveedor, sin presuponer control DNS del origen. No se escribirán tokens inventados ni se retirarán verificaciones existentes. Se separan preparación, publicación autorizada y confirmación del proveedor.

El responsable confirma el 2026-12-02 que ninguno de los dos servicios está configurado y pide continuar la implementación, preparando la configuración posterior y los pasos personales. T-004 queda condicionada a esos pasos y a la disponibilidad de datos. El [procedimiento](seguimiento-en-buscadores.md) conserva las fuentes oficiales consultadas; la decisión de no añadir marcado `WebSite` se apoya en la [restricción de Google para subdirectorios](https://developers.google.com/search/docs/appearance/site-names?hl=en).

## Casos de uso

<a id="uc-001"></a>
### UC-001 — Reconocer el framework y sus recursos oficiales

**Actores:** visitante y buscador. **Requisitos:** [REQ-010](../../project-definition.md#req-010), [REQ-007](../../project-definition.md#req-007), [REQ-008](../../project-definition.md#req-008).

Las doce páginas sitúan su tema en Sencif como framework de desarrollo de software con agentes de IA, dirigido por intenciones y con trazabilidad documental. Mantienen equivalencia entre idiomas, recursos oficiales y navegación, sin atribuir identidades ajenas.

<a id="uc-002"></a>
### UC-002 — Preparar y comprobar el acceso de propietario

**Actor:** responsable del proyecto. **Requisitos:** [REQ-011](../../project-definition.md#req-011), [REQ-010](../../project-definition.md#req-010).

Comprobar el alcance de la propiedad y permisos, seleccionar un método compatible, revisar la publicación de la señal auténtica y registrar la confirmación externa. Comunicar el sitemap mediante cada herramienta y conservar su respuesta. Un GET público y un token local no acreditan estos estados.

<a id="uc-003"></a>
### UC-003 — Medir y comparar indexación y rendimiento

**Actor:** responsable del proyecto. **Requisitos:** [REQ-011](../../project-definition.md#req-011), [REQ-007](../../project-definition.md#req-007).

Inspeccionar las doce canónicas y motivos de exclusión; exportar consultas y páginas con métricas disponibles, fecha, fuente, período, país, dispositivo y demás filtros. Distinguir idiomas por URL, marca y categoría. Conservar ausencias como desconocidas y comparar períodos y filtros equivalentes dentro del mismo buscador. Revisar posibles confusiones solo cuando existan datos observables.

<a id="uc-004"></a>
### UC-004 — Distinguir la preparación del incremento y su estado público

**Actor:** responsable y agente que valida. **Requisitos:** [REQ-010](../../project-definition.md#req-010), [REQ-011](../../project-definition.md#req-011), [REQ-007](../../project-definition.md#req-007), [REQ-008](../../project-definition.md#req-008).

Ejecutar comprobaciones locales y GET HTTPS sobre la versión publicada, registrando diferencias sin publicar cambios. Separar preparación técnica, confirmación externa e informes de rendimiento. Identificar criterios no ejecutados y limitaciones.

## Tareas

### T-001 — Precisar la identidad bilingüe en las páginas existentes

**Casos de uso:** [UC-001](#uc-001).

Revisar las seis parejas, ajustar títulos y descripciones particulares y los textos de presentación necesarios para identificar el framework y su trazabilidad. Conservar enlaces oficiales, rutas, anclas, canónicas, alternas, estructura, estilos y marca. Documentar componentes HTML reales mediante diagramas y SVG.

### T-002 — Documentar el procedimiento y preparar registros reproducibles

**Casos de uso:** [UC-002](#uc-002), [UC-003](#uc-003), [UC-004](#uc-004).

Crear el procedimiento interno de Google y Bing con fuentes oficiales vigentes, límites del subdirectorio, permisos, señales auténticas, sitemap e inspección de URLs. Preparar un registro inicial con estados y métricas desconocidos donde no haya evidencia, inventario de las doce URLs y campos para consultas y páginas. Definir captura, conservación de exportaciones, segmentación, comparación y registro de cambios. Comprobar la coherencia del registro y recorrer documentalmente las instrucciones; distinguir este recorrido de la ejecución en una cuenta. Crear diagramas y SVG del flujo documental.

### T-003 — Validar el incremento local y contrastar la publicación

**Casos de uso:** [UC-001](#uc-001), [UC-004](#uc-004).

Verificar las herramientas mediante `environment`, reutilizar los comprobadores y pruebas de detección y ejecutar la regresión de navegador bajo raíz y `/sencif-web/`, con/sin JavaScript, a 390/1440 px. Consultar por HTTPS las páginas, sitemap, recursos y robots; conservar las diferencias esperables con la publicación anterior y revisar sus metadatos. Verificar los recursos oficiales afectados. Generar los diagramas/SVG, comprobar enlaces, actualizar tareas, validación y mapa acumulado. Las herramientas no disponibles y los fallos se registran sin declararlos superados.

### T-004 — Obtener confirmaciones y medición de Google y Bing

**Casos de uso:** [UC-002](#uc-002), [UC-003](#uc-003), [UC-004](#uc-004).

Con los accesos efectivos, recorrer ambos servicios y conservar confirmaciones de propiedad/permisos, estado del sitemap, inspección de URLs y exportaciones de rendimiento. Completar el registro inicial con datos fieles a las fuentes; comparar períodos solo si existe historial. Si faltan acceso, token, publicación autorizada o datos, dejar esta tarea sin marcar y detallar la dependencia por buscador. No publicar por esta tarea ni atribuir estados externos sin evidencia. Generar diagramas y SVG cuando la tarea se complete.

### Continuación del 2026-12-03

El responsable comunica que Google y Bing ya están configurados y aporta capturas: acceso a ambos paneles, portadas inglesa y española indexadas en Google, sitemap correcto en Bing con doce URLs y envío aceptado en Google con fallo de lectura. La prueba en vivo del XML desde Google resulta satisfactoria. Rendimiento consultado: Google está procesando los datos y Bing pide 48 horas. Se conserva el registro del 2026-12-02 y se añade un registro fechado; T-004 permanece parcial por resultados externos pendientes.

### T-005 — Compatibilidad del comprobador con el archivo de verificación

**Casos de uso:** [UC-002](#uc-002), [UC-004](#uc-004).

El archivo existente `docs/googlea8ff73be916657da.html` hace fallar el comprobador porque se interpreta como una página editorial. Adaptar `load_pages()` para separar exclusivamente archivos Google de la raíz cuyo nombre y contenido coincidan con el formato de verificación. Rechazar contenido incorrecto y conservar las comprobaciones ordinarias para cualquier otra página. No modificar la señal ni incluirla en el sitemap. Añadir regresiones de clasificación y generación segura; ejecutar la suite y el contraste público, documentar sus límites y generar diagramas/SVG. Actualizar procedimiento, tareas, validación y mapa sin atribuir estados externos no consultados.

## Correspondencia con los criterios de éxito

1. Identidad coherente y equivalencia: T-001 y T-003, revisión de doce páginas y navegador.
2. Identidad fiel y marcado aplicable: T-001, revisión de fuentes; sin marcado estructurado nuevo.
3. Regresión y contraste público: T-003 y T-005, resultados locales y públicos separados; archivo de verificación compatible con los comprobadores.
4. Procedimiento aplicable: T-002; confirmación efectiva en los servicios: T-004.
5. Medición inicial con evidencias: T-004; T-002 prepara el registro sin inventar mediciones.
6. Repetición y comparación: T-002; comparación real sujeta a historial en T-004.
7. Validación fiel y explícitamente parcial si faltan condiciones externas: T-002 a T-004.

## Participación de agentes de IA

| Agente | Proveedor | Modelo | Actividades | Fecha |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 | Lectura normativa, comprobación de requisitos, intención y mapa; contraste de fuentes reutilizables; planificación; diagnóstico inicial de herramientas y disponibilidad de sesiones; consulta de documentación oficial de buscadores | 2026-12-02 |
| Codex | OpenAI | GPT-6 | Revisión de la continuación comunicada y las capturas del responsable; diagnóstico del archivo de verificación y planificación de T-005; revisión final de cobertura y dependencias externas | 2026-12-03 |
