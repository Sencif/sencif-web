# Plan de trabajo: Visibilidad en buscadores

## Referencias y alcance

- Intención: [Visibilidad en buscadores](../../intention-catalog/visibilidad-en-buscadores/visibilidad-en-buscadores.md).
- Requisitos: [REQ-010](../../project-definition.md#req-010), [REQ-007](../../project-definition.md#req-007) y [REQ-008](../../project-definition.md#req-008).
- Configuración: `first-work-plan=false`; ejecución continua. No modificar `approved-plan`.
- Fecha: 2026-12-01. La definición global recoge la confirmación del responsable de `https://sencif.github.io/sencif-web/` como URL pública definitiva. Esta confirmación no autoriza publicar ni modificar el alojamiento.

## Reutilización y punto de partida

Se ha leído el [mapa acumulado](../code-map.md) y contrastado con las doce páginas HTML existentes, los estilos y el selector de idioma. Las seis parejas de páginas ya incluyen títulos, descripciones, canónicas propias, alternas absolutas `en`, `es` y `x-default`, navegación HTML y contenido estático. Al iniciar la iteración no existían sitemap ni herramienta persistente para comprobar su actualización; T-002 los incorporó. Se conservarán el diseño, los archivos y los identificadores existentes. No se requiere modificar la interfaz, el CSS ni el comportamiento del selector.

Los diez requisitos tienen identificadores únicos y anclas explícitas coherentes; los requisitos de la intención existen. Hay cambios previos del usuario en el repositorio que deben preservarse.

## Casos de uso

<a id="uc-001"></a>
### UC-001 — Interpretar y recorrer el contenido bilingüe

**Actores:** persona visitante y rastreador.

**Requisitos:** [REQ-010](../../project-definition.md#req-010), [REQ-007](../../project-definition.md#req-007), [REQ-008](../../project-definition.md#req-008).

Cada página comunica su tema e idioma mediante título, descripción, encabezados y contenido HTML. El visitante recorre las páginas y cambia a la versión equivalente, incluso sin JavaScript. Cada documento conserva su canónica y declara alternas recíprocas.

<a id="uc-002"></a>
### UC-002 — Descubrir las URLs públicas canónicas

**Actores:** buscador y persona que mantiene el sitio.

**Requisitos:** [REQ-010](../../project-definition.md#req-010), [REQ-007](../../project-definition.md#req-007).

El sitemap XML incluye exactamente las canónicas de las páginas HTML públicas, sin duplicados ni documentos internos. Su mantenimiento se realiza mediante una herramienta de desarrollo, sin compilación ni dependencias de ejecución de la web. Las alternas continúan en el HTML, sin duplicar esa información en el sitemap. Se conserva el acceso bajo raíz local y prefijo de proyecto.

<a id="uc-003"></a>
### UC-003 — Verificar preparación local y disponibilidad pública

**Actores:** responsable del proyecto y agente que valida.

**Requisitos:** [REQ-010](../../project-definition.md#req-010), [REQ-007](../../project-definition.md#req-007), [REQ-008](../../project-definition.md#req-008).

Las comprobaciones reproducibles detectan metadatos, enlaces, fragmentos, recursos, idioma, canónicas, alternas y sitemap incoherentes, así como restricciones HTML de indexación. La navegación de escritorio y móvil se prueba con y sin JavaScript en las dos bases locales. Sobre la web ya publicada se verifican por HTTPS las respuestas, redirecciones, recursos, cabeceras y reglas de robots efectivas del origen. Se distinguen resultados locales, públicos y pendientes.

## Tareas

### T-001 — Revisar los metadatos y el contenido de las doce páginas

**Casos de uso:** [UC-001](#uc-001).

Revisar las seis parejas existentes, su equivalencia, títulos y descripciones particulares, jerarquía semántica, enlaces y canónicas. Precisar los textos descriptivos cuando sea necesario dentro del alcance SEO. Reparar los caracteres deteriorados detectados en el HTML inglés y retirar las afirmaciones actuales de privacidad del repositorio en las dos guías de estructura, coherentemente con las evidencias públicas de la iteración 7. Conservar diseño, contenido normativo y navegación. Documentar los componentes reales mediante diagramas y SVG.

### T-002 — Incorporar y mantener el sitemap

**Casos de uso:** [UC-002](#uc-002), [UC-003](#uc-003).

Crear `docs/sitemap.xml` con las doce canónicas confirmadas. Añadir una herramienta de desarrollo en `tests/` que descubra el HTML público, valide sus metadatos, idioma, jerarquía, enlaces y recursos, alcance desde la portada, reciprocidad de alternas, canónicas y coincidencia exacta del sitemap; permitir regenerar el XML solo tras validar las fuentes. Probar mediante mutaciones que se detectan roturas y cambios del inventario. Documentar comandos de mantenimiento y la URL del sitemap fuera del contenido público.

No añadir un `docs/robots.txt` que se presente como política efectiva del origen: en GitHub Pages de proyecto la ruta normativa es `https://sencif.github.io/robots.txt`. Se comprobará esa ruta en la validación pública. No añadir directivas redundantes `index,follow` ni fechas de modificación inventadas.

### T-003 — Ejecutar la validación local y registrar evidencias

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002), [UC-003](#uc-003).

Verificar PlantUML y Playwright mediante la skill `environment`. Ejecutar comprobación estática, pruebas de detección de errores y regresión en navegador a 390 y 1440 px, desde la raíz y `/sencif-web/`, con y sin JavaScript. Revisar acceso HTML a las doce páginas, selector, fragmentos, menú móvil, recursos y ausencia de desbordamiento y errores. Conservar resultados, generar los diagramas/SVG de las tareas completadas, validar sus enlaces y actualizar informe y mapa acumulado.

### T-004 — Validar el alojamiento público existente

**Casos de uso:** [UC-003](#uc-003).

Comprobar sin credenciales las doce canónicas, el sitemap y los recursos referenciados; respuestas HTTPS, redirecciones, canónicas/alternas efectivamente servidas, `X-Robots-Tag`, posibles cabeceras `Link` y reglas de `https://sencif.github.io/robots.txt` para Googlebot, Bingbot y agentes genéricos. Comparar lo publicado con este incremento. La definición global confirma que el sitio ya está publicado y autoriza estas comprobaciones de solo lectura. Guardar evidencia reproducible con `tests/public_seo.py`, reutilizando `check_site()` sobre una copia descargada; comparar contenido y huellas con el incremento local. Si la versión pública no incluye el incremento o falla alguna comprobación, mantener la tarea pendiente y registrar el límite. Generar los diagramas y SVG de T-004 cuando se complete. No publicar, cambiar permisos ni configurar alojamiento por esta tarea.

## Criterios de éxito y comprobaciones

1. T-001 y T-003: títulos y descripciones propios de cada página e idioma; revisión semántica frente al contenido existente, sin promesas nuevas.
2. T-002 y T-003: resolución de enlaces/fragmentos y acceso desde la portada; navegación HTML con JavaScript desactivado.
3. T-001 a T-003: idioma, canónica propia, alternas recíprocas y selector funcional en ambas direcciones.
4. T-002 y T-004: XML con el conjunto exacto de canónicas confirmadas; generación reproducible y detección de altas/bajas. Verificar también su accesibilidad pública en el alojamiento existente.
5. T-002 a T-004: ausencia de restricciones HTML locales; cabeceras y robots efectivos sujetos a la comprobación pública.
6. T-003: regresión bajo ambas bases locales y ambos tamaños, con y sin JavaScript; límites de motores de navegador explícitos.
7. T-004: validación pública independiente; la intención seguirá parcialmente validada mientras esta tarea permanezca pendiente.

## Participación de agentes de IA

| Agente | Proveedor | Modelo | Actividades | Fecha |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 | Lectura de configuración, definición, intención y mapa; verificación de requisitos y revisión del HTML existente; preparación del plan y registro de la URL confirmada por el responsable; revisión de continuidad del plan, sus criterios y la tarea pública pendiente; contraste del plan con la confirmación de publicación recogida en la definición | 2026-12-01 |
| Codex | OpenAI | GPT-6 | Revisión final del plan, generación y revisión de diagramas/SVG de T-004, actualización de tareas, validación y mapa acumulado, verificación final de enlaces y evidencias | 2026-12-02 |
