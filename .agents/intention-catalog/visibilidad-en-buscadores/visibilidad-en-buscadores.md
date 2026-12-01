# Intención: Visibilidad en buscadores

## 1. Intención

Preparar las páginas públicas de Sencif Web para que los diferentes buscadores, incluidos Google y Bing, puedan descubrirlas, rastrearlas e interpretar su contenido, facilitando que desarrolladores y equipos de ingeniería encuentren información sobre Sencif y el desarrollo de software dirigido por intenciones en inglés y español.

Esta intención desarrolla [REQ-010](../../project-definition.md#req-010) y cubre los aspectos de equivalencia lingüística y navegación necesarios para el SEO de [REQ-007](../../project-definition.md#req-007) y [REQ-008](../../project-definition.md#req-008). Comprende la revisión de las páginas existentes, los recursos de descubrimiento y su validación local y pública. Las comprobaciones públicas se realizarán cuando el sitio esté publicado con autorización; su definición no implica autorizar ese despliegue.

## 2. Contexto del dominio

- **Descubrimiento:** identificación de las URLs del sitio mediante enlaces y el sitemap.
- **Rastreo:** acceso de los buscadores a las páginas y a los recursos necesarios para interpretar su contenido.
- **Indexación:** incorporación de una página al índice de un buscador. Su preparación técnica puede comprobarse, pero la decisión de indexarla corresponde al buscador.
- **URL canónica:** dirección pública de referencia de cada página. Cada versión lingüística tendrá su propia URL canónica y enlaces a su equivalente en el otro idioma.
- **Sitemap:** relación de URLs públicas que se desean dar a conocer a los buscadores y que deberá mantenerse coherente con las páginas publicadas.
- **Metadatos y contenido descriptivo:** títulos, descripciones, idioma, encabezados y textos que permiten comprender el tema y la finalidad de cada página.

El sitio ya dispone de páginas HTML independientes en ambos idiomas y de metadatos y referencias lingüísticas que deberán revisarse y reutilizarse cuando sean correctos. La URL inicial prevista en la [definición global](../../project-definition.md#8-despliegue) es `https://sencif.github.io/sencif-web/`; no se considera confirmada ni disponible por el mero hecho de figurar en los documentos o en el HTML.

## 3. Criterios de éxito

1. Todas las páginas públicas incluidas en el incremento cuentan con un título y una descripción propios, adecuados a su contenido e idioma. Sus encabezados y textos identifican claramente el tema y explican Sencif con términos comprensibles para su público, sin alterar la exactitud de las guías existentes.
2. Todas esas páginas son accesibles mediante enlaces HTML navegables desde el sitio. El contenido esencial y los enlaces necesarios para recorrerlo están disponibles sin ejecutar JavaScript; no hay destinos internos inexistentes ni fragmentos rotos en el alcance revisado.
3. Las versiones inglesa y española conservan la equivalencia semántica y funcional. Cada página identifica su idioma y enlaza mediante `hreflang` con su equivalente real; los enlaces entre idiomas son recíprocos y las URLs canónicas identifican la versión correspondiente.
4. Una vez confirmada la URL pública definitiva, existe un sitemap válido y accesible que incluye las URLs canónicas de todas las páginas públicas que deban indexarse en ambos idiomas. No contiene rutas locales, páginas inexistentes ni recursos internos de desarrollo y se mantiene actualizado cuando cambia el conjunto de páginas publicadas.
5. Las páginas que deban indexarse no tienen restricciones involuntarias de rastreo o indexación. Las directivas presentes en HTML, cabeceras HTTP o `robots.txt`, cuando exista, son coherentes con ese objetivo y con la configuración efectiva del alojamiento.
6. La validación local acredita la coherencia de los metadatos, enlaces, idiomas, URLs canónicas y sitemap, y conserva el funcionamiento del sitio bajo la raíz local y el prefijo de proyecto de GitHub Pages.
7. Tras la publicación autorizada, se comprueba por HTTPS y sin autenticación que las páginas, el sitemap y los recursos necesarios son accesibles en la URL definitiva, que las respuestas y redirecciones son coherentes con las URLs canónicas y que el alojamiento no introduce bloqueos involuntarios. El informe diferencia los resultados locales de los públicos y registra cualquier comprobación no ejecutada. La intención no se declara íntegramente validada mientras falten estas comprobaciones públicas.

## 4. Validación

- **Criterio 1:** revisar el título, la descripción, la jerarquía de encabezados y el contenido de cada página frente a su finalidad y a las fuentes documentales de Sencif. Comparar ambas versiones para comprobar su significado y exactitud.
- **Criterios 2 y 3:** comprobar los destinos de los enlaces y los fragmentos, las etiquetas de idioma, la reciprocidad de los `hreflang` y la correspondencia de las URLs canónicas. Recorrer la navegación y el selector de idioma en escritorio y móvil; verificar también el contenido y los enlaces con JavaScript desactivado.
- **Criterio 4:** analizar la validez del sitemap y comparar sus entradas con el conjunto de páginas públicas y sus URLs canónicas. Comprobar la ausencia de duplicados, rutas locales y documentos internos, así como su actualización cuando se incorporan o retiran páginas.
- **Criterio 5:** revisar las directivas de indexación presentes en los documentos y, cuando estén disponibles, las cabeceras HTTP y las reglas de `robots.txt` aplicables a las URLs publicadas. Registrar cualquier limitación que no pueda determinarse desde el entorno local.
- **Criterio 6:** servir el sitio localmente tanto desde su raíz como bajo `/sencif-web/` y ejecutar las comprobaciones pertinentes de navegación, idioma, recursos y regresión conforme a la [estrategia global](../../project-definition.md#7-desarrollo-incremental). Usar Playwright CLI o su invocación compatible para las comprobaciones de interfaz y registrar las evidencias y límites efectivos.
- **Criterio 7:** después de la publicación autorizada, efectuar peticiones HTTPS sin credenciales a las páginas, el sitemap y los recursos necesarios; examinar códigos de respuesta, redirecciones, metadatos y restricciones del alojamiento. Contrastar las URLs finales con las declaradas como canónicas y alternas. Mientras no sea posible, registrar este criterio como pendiente de validación pública, sin sustituirlo por resultados locales.

Estas comprobaciones se describen para su ejecución durante el desarrollo de la intención; este documento no acredita que se hayan realizado. La aparición efectiva en un índice o una posición concreta en los resultados no son pruebas exigibles para acreditar la preparación técnica.

## 5. Restricciones

- Aplicar las directrices de [calidad y seguridad](../../project-definition.md#4-calidad-y-seguridad), [tecnología](../../project-definition.md#5-tecnología) y [arquitectura](../../project-definition.md#6-arquitectura) del proyecto. Mantener el sitio estático, bilingüe y sin nuevas dependencias de ejecución.
- Limitar los cambios al contenido descriptivo y a los mecanismos necesarios para satisfacer [REQ-010](../../project-definition.md#req-010), preservando las capacidades y la identidad visual existentes.
- Publicar únicamente los recursos web previstos en `../../../docs/`. La inclusión del sitemap no modifica la separación entre contenido público y documentación interna.
- Confirmar la URL pública definitiva antes de dar por válidos el sitemap y las comprobaciones públicas. Si cambia el dominio o el prefijo de publicación, mantener coherentes las URLs canónicas, las referencias lingüísticas y el sitemap.
- Respetar la autorización expresa de publicación establecida en la [definición global](../../project-definition.md#8-despliegue). Esta intención define la preparación y las comprobaciones de SEO; no autoriza publicar ni modificar el alojamiento.
- No presentar la preparación del sitio como garantía de indexación, posición en resultados o volumen de visitas. Los resultados dependientes de cada buscador se distinguirán de las comprobaciones que controla el proyecto.

## 6. Consideraciones éticas

Los títulos, descripciones y contenidos deben representar fielmente las capacidades de Sencif y las evidencias disponibles, evitando inducir a las personas visitantes a esperar funcionalidades o resultados no acreditados. El contenido ofrecido a los buscadores será coherente con el contenido accesible a las personas.

Se mantienen las reglas de privacidad del proyecto: esta intención no requiere recoger datos de visitantes ni incorporar rastreadores o cookies. El sitemap contendrá exclusivamente las URLs del sitio destinadas a ser públicas y no expondrá documentos internos ni información sensible.
