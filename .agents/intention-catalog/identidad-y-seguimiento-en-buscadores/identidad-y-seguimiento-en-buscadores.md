# Intención: Identidad y seguimiento en buscadores

## 1. Intención

Mejorar la visibilidad de Sencif en los buscadores, reforzando su identificación como framework de desarrollo de software con agentes de IA, dirigido por intenciones y con trazabilidad documental. Facilitar que desarrolladores y equipos de ingeniería reconozcan sus recursos oficiales y lo diferencien de otras entidades con denominaciones similares, como Sensif y Sensify.

Proporcionar al responsable del proyecto mecanismos y un procedimiento reproducible para conocer la indexación efectiva del sitio y evaluar su posicionamiento y evolución, inicialmente en Google y Bing.

Esta intención desarrolla la ampliación de identidad de [REQ-010](../../project-definition.md#req-010) y el seguimiento descrito en [REQ-011](../../project-definition.md#req-011). Incluye los aspectos de equivalencia de contenido de [REQ-007](../../project-definition.md#req-007) y de identificación de recursos oficiales de [REQ-008](../../project-definition.md#req-008) afectados por el incremento.

Se parte de la preparación técnica y la validación pública documentadas en la [iteración 8](../../iterations/iteration-8/visibilidad-en-buscadores.validation.md). Se reutilizarán los metadatos, las canónicas, las alternas lingüísticas, el sitemap y sus comprobaciones cuando sigan siendo adecuados. La nueva intención no modifica los resultados históricos ni presupone que aquella validación demostrara indexación o posicionamiento.

## 2. Contexto del dominio

- **Identidad de Sencif:** correspondencia coherente entre su nombre, su descripción como framework, sus capacidades documentadas y sus recursos oficiales. Sensif y Sensify no son nombres alternativos de Sencif.
- **Preparación técnica e indexación efectiva:** una página accesible y técnicamente indexable puede no estar incluida en el índice de un buscador. La respuesta pública del sitio y el estado comunicado por cada buscador son evidencias diferentes.
- **Propiedad y acceso:** las herramientas para propietarios de sitios requieren acreditar la propiedad o disponer de permisos. La URL pública es `https://sencif.github.io/sencif-web/`; no se presupone control del dominio compartido de GitHub Pages.
- **Rendimiento de búsqueda:** consultas y páginas con impresiones, clics, tasa de clics (CTR) y posición media, según la disponibilidad y definición de cada servicio. La posición media no representa una posición fija para todas las personas o búsquedas.
- **Búsquedas de marca y de categoría:** las primeras incluyen el nombre Sencif; las segundas describen su ámbito, como «framework de desarrollo de software con agentes de IA» y sus equivalentes en inglés. Los posibles indicios de confusión se analizarán cuando existan datos, sin asumir la intención de una persona a partir de una consulta.
- **Medición inicial y comparación:** observaciones fechadas con fuente, período y filtros que permitan repetir la evaluación y comparar períodos equivalentes. Las versiones lingüísticas se distinguirán mediante sus URLs.

La disponibilidad actual de cuentas, permisos y datos de Google Search Console y Bing Webmaster Tools deberá comprobarse durante la ejecución. Su existencia no se da por acreditada al definir esta intención.

## 3. Criterios de éxito

1. Las páginas existentes incluidas en el incremento identifican de forma coherente a Sencif como framework de desarrollo de software con agentes de IA, dirigido por intenciones y con trazabilidad documental. Los títulos, descripciones, encabezados, contenido visible y enlaces oficiales concuerdan con la finalidad de cada página y mantienen equivalencia en inglés y español.
2. Los elementos de identidad no presentan Sensif o Sensify como nombres alternativos ni atribuyen afiliaciones o relaciones no verificadas. No se requiere mencionar estas entidades en la web. Si se incorporan datos estructurados, representan hechos verificables, concuerdan con el contenido visible y respetan las restricciones de la URL publicada y de cada buscador.
3. Las mejoras conservan la navegación, el cambio de idioma, las URLs canónicas, las alternas, el sitemap, la accesibilidad del contenido esencial sin JavaScript y el funcionamiento bajo la raíz local y el prefijo de GitHub Pages. Se comprueba el contenido público y se registra cualquier diferencia con el incremento local.
4. Existe un procedimiento aplicable a Google y Bing para verificar la propiedad o comprobar permisos, comunicar el sitemap y consultar la indexación de las páginas, incluidos los motivos de exclusión y errores disponibles. Identifica el método compatible con el alojamiento y distingue la preparación local, la publicación de los mecanismos y la confirmación del servicio externo.
5. Se obtiene una medición inicial con las evidencias disponibles de indexación y rendimiento de búsqueda. El registro identifica buscador, fuente, fecha, período, páginas, consultas y filtros aplicados; incluye impresiones, clics, CTR y posición media cuando se ofrezcan. Distingue las versiones lingüísticas y las búsquedas de marca y categoría, e identifica los datos no disponibles.
6. El responsable dispone de instrucciones para repetir la medición, conservar las evidencias y comparar períodos equivalentes y filtros coherentes. Puede contextualizar las variaciones con los cambios del sitio, sin atribuirles automáticamente causalidad ni combinar como equivalentes métricas de servicios con definiciones diferentes.
7. El informe de validación distingue preparación técnica, indexación y rendimiento observados. Identifica por buscador los accesos, publicaciones o datos pendientes y los retrasos o límites de cobertura. La falta de datos no se registra como cero; las búsquedas manuales se documentan como observaciones contextuales y no como prueba exhaustiva de indexación. Si faltan condiciones externas, la validación queda expresamente parcial, con los criterios afectados sin dar por superados.

## 4. Validación

- **Criterios 1 y 2:** revisar las páginas y sus metadatos frente a la definición y las fuentes de Sencif; contrastar las versiones inglesa y española y comprobar los enlaces oficiales afectados. Revisar cualquier marcado estructurado incorporado, su correspondencia semántica con el framework y su aplicabilidad según la documentación oficial vigente. La evidencia será el inventario de páginas revisadas, los resultados y las limitaciones detectadas.
- **Criterio 3:** reutilizar y adaptar las comprobaciones SEO y de regresión existentes. Aplicar la [estrategia global de validación](../../project-definition.md#7-desarrollo-incremental), incluidas las comprobaciones de navegador cuando se afecte a la interfaz, bajo ambas bases de publicación y con el contenido esencial disponible sin JavaScript. Contrastar por HTTPS el contenido publicado con el incremento y registrar las diferencias; un resultado local no acreditará una actualización pública.
- **Criterio 4:** recorrer el procedimiento de cada servicio con los permisos disponibles. Conservar evidencia de la propiedad o acceso confirmado, del estado del sitemap y de las consultas de indexación. Si alguna operación no puede ejecutarse, identificar el punto pendiente y su dependencia. Un archivo o metadato local no sustituirá la confirmación externa.
- **Criterio 5:** revisar los informes de indexación y rendimiento disponibles y conservar los datos o evidencias necesarios para reproducir su interpretación. Comprobar que se registran fechas, períodos, filtros y limitaciones, y que las métricas coinciden con la fuente. Cuando no haya datos suficientes, documentar su ausencia sin inventar una medición.
- **Criterio 6:** comprobar que las instrucciones permiten repetir las consultas y aplicar los mismos filtros. Comparar períodos equivalentes cuando exista historial suficiente; si aún no existe, dejar la comparación temporal pendiente y validar únicamente la parte del procedimiento que pueda ejecutarse.
- **Criterio 7:** contrastar el informe con las evidencias reales y verificar que cada criterio tiene un resultado explícito, diferenciando lo comprobado, lo fallido y lo no ejecutado. Revisar que no se prometen indexación inmediata, una posición determinada o aumentos de tráfico garantizados.

Estas comprobaciones se definen para la ejecución de la intención; este documento no acredita su realización ni la activación de los mecanismos externos.

## 5. Restricciones

- Aplicar las directrices de [calidad y seguridad](../../project-definition.md#4-calidad-y-seguridad), [tecnología](../../project-definition.md#5-tecnología) y [arquitectura](../../project-definition.md#6-arquitectura). Conservar el sitio estático, bilingüe y su identidad visual aprobada.
- Limitar el incremento a la identificación de Sencif y al seguimiento de visibilidad. Reutilizar las páginas y comprobaciones existentes; el seguimiento será gestión interna del proyecto y no requerirá un panel público, cuentas de visitantes, backend ni nuevas dependencias de ejecución.
- Utilizar los mecanismos de Google Search Console y Bing Webmaster Tools compatibles con la propiedad y los permisos efectivos. No presuponer cuentas verificadas, acceso al dominio compartido ni disponibilidad inmediata de informes.
- Respetar las reglas de [despliegue](../../project-definition.md#8-despliegue): las consultas públicas de solo lectura sobre el sitio existente no requieren otra autorización de publicación; las nuevas actualizaciones públicas sí requieren autorización expresa. La selección de esta intención no autoriza publicar cambios.
- Conservar el procedimiento, los resultados y las limitaciones de seguimiento en la documentación interna de la iteración correspondiente, manteniendo separados los recursos públicos y los artefactos internos. No modificar los registros de la iteración 8 para atribuirles los nuevos resultados.
- La evaluación se basará en datos disponibles y repetibles, sin exigir un umbral de posición, impresiones o clics ni una fecha de indexación que dependan de los buscadores. No se presupone una programación automática de consultas.

## 6. Consideraciones éticas

La identificación del framework debe ayudar a las personas a reconocer el recurso que buscan. Se describirán fielmente las capacidades de Sencif, sin atribuir relaciones no verificadas con otras entidades ni utilizar sus nombres como identidades alternativas para atraer tráfico. El contenido ofrecido a los buscadores será coherente con el contenido accesible a las personas.

El seguimiento respetará la privacidad definida por el proyecto y no añadirá rastreadores ni cookies al sitio. Las credenciales y los secretos permanecerán fuera del repositorio. Al conservar informes o capturas, se evitará incorporar información personal de las cuentas o datos sensibles innecesarios para la evaluación, teniendo en cuenta que la documentación interna del proyecto también puede ser pública en GitHub.

Las conclusiones reflejarán los límites de los datos: ausencia de información no equivale a ausencia de búsquedas, una consulta no demuestra la intención individual y una variación temporal no demuestra por sí sola el efecto de un cambio del sitio.
