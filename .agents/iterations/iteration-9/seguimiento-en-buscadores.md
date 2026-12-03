# Configuración y seguimiento de Sencif en Google y Bing

Procedimiento interno de la iteración 9, revisado el 2026-12-03. Desarrolla [REQ-011](../../project-definition.md#req-011) y la identidad de [REQ-010](../../project-definition.md#req-010), con segmentación lingüística de [REQ-007](../../project-definition.md#req-007). No forma parte de la web pública.

El responsable confirma el **2026-12-03 que Google y Bing ya están configurados**. Las capturas aportadas permiten confirmar el acceso a ambos paneles, las portadas inglesa y española indexadas en Google, y el sitemap correcto en Bing con doce URLs descubiertas. Google acepta el envío, pero muestra «No se ha podido obtener» / «No se ha podido leer el sitemap». El enlace abre la URL correcta. Se conserva el [registro inicial del 2026-12-02](artifacts/medicion-inicial.json) como antecedente y se añade el [registro actual](artifacts/2026-12-03-seguimiento.json) con el [resumen de capturas](artifacts/2026-12-03-paneles.md). Las instrucciones de alta son referencia para futuras recuperaciones; no deben repetirse si el acceso sigue operativo.

La comprobación pública del 2026-12-03 confirma dieciocho archivos HTTP 200 y coincidentes con los locales, incluido el archivo de verificación Google. El sitemap contiene doce canónicas y responde igual con cabeceras genérica, Googlebot y Bingbot; esto no reproduce el acceso de rastreadores reales. Evidencias: [contraste público](artifacts/2026-12-03-public-validation.json) y [respuestas del sitemap](artifacts/2026-12-03-sitemap-agents.json). Para el fallo de Google, realizar una inspección en vivo de la URL del sitemap y revisar obtención y permiso de rastreo según la [ayuda oficial](https://support.google.com/webmasters/answer/7451001?hl=en). No atribuir una causa temporal ni corregir el XML sin evidencia de un defecto.

## 1. Datos que utilizarás

| Dato | Valor |
|---|---|
| Nombre | Sencif |
| Descripción | Framework ligero de desarrollo de software con agentes de IA, dirigido por intenciones y con trazabilidad documental |
| Web y prefijo de propiedad | `https://sencif.github.io/sencif-web/` |
| Portada inglesa | `https://sencif.github.io/sencif-web/` |
| Portada española | `https://sencif.github.io/sencif-web/es/` |
| Sitemap | `https://sencif.github.io/sencif-web/sitemap.xml` |
| Repositorio del framework | [Sencif/Sencif](https://github.com/Sencif/Sencif) |
| Repositorio del sitio | [Sencif/sencif-web](https://github.com/Sencif/sencif-web) |

Las doce canónicas que se inspeccionarán están en el registro inicial y en [sitemap.xml](../../../docs/sitemap.xml). El idioma se identifica por URL: `/sencif-web/es/` para español y las seis rutas restantes del inventario para inglés. No se infiere el idioma del visitante de su país.

## 2. Google Search Console: pasos personales

1. Inicia sesión personalmente en [Google Search Console](https://search.google.com/search-console/). En el selector de propiedades comprueba si ya existe el prefijo exacto y tu nivel de acceso. Si otro propietario lo administra, puede concederte acceso; registra el permiso confirmado sin volver a crear una propiedad innecesariamente.
2. Si no existe, elige **Añadir propiedad → Prefijo de URL** y escribe `https://sencif.github.io/sencif-web/`, incluido HTTPS y la barra final. No selecciones una propiedad de dominio: este repositorio no acredita control DNS de `github.io` ni del origen compartido.
3. Selecciona **Etiqueta HTML** y copia la etiqueta auténtica `google-site-verification` que te muestre el servicio. Conserva la pantalla abierta. La etiqueta es una señal pública de verificación; no compartas credenciales, cookies ni códigos de acceso.
4. Incorpora esa etiqueta, exactamente como la entrega Google, dentro del `<head>` de [docs/index.html](../../../docs/index.html), antes de `</head>`. Puedes pedir al agente que prepare este cambio local con la etiqueta real. No la añadas a todas las páginas ni reemplaces otras verificaciones. No se ha añadido ningún token provisional en esta iteración.
5. Revisa el cambio y autoriza expresamente su publicación según las [reglas de despliegue](../../project-definition.md#8-despliegue). La preparación local no publica el token. Después de publicar, abre la URL inglesa por HTTPS y su código fuente, comprueba que la etiqueta real está en el `head` servido y que no existe redirección a otra propiedad.
6. Vuelve a Search Console y pulsa **Verificar**. Conserva la confirmación y la fecha, el prefijo y el método. Si falla, guarda el motivo y revisa ruta, caché y etiqueta publicada; no marques la propiedad verificada hasta obtener la confirmación. Mantén la etiqueta después de verificar, pues Google puede volver a comprobarla. El método alternativo de archivo HTML solo se usará si puedes servir el archivo auténtico en la URL exacta indicada por Google; no lo renombres ni sustituyas por uno inventado. [Verificación oficial](https://support.google.com/webmasters/answer/9008080?hl=en&popup=false).
7. Con permiso de propietario, abre **Sitemaps**, comunica `https://sencif.github.io/sencif-web/sitemap.xml` y registra fecha, estado, última lectura y errores. Si la interfaz ya muestra el prefijo, introduce solamente `sitemap.xml` y comprueba la URL resultante. Un estado correcto de lectura del sitemap no acredita indexación de las páginas. [Informe oficial de sitemaps](https://support.google.com/webmasters/answer/7451001?hl=en).
8. En **Inspección de URLs**, consulta cada una de las doce canónicas. Guarda estado del índice, motivo de exclusión si existe, última exploración y canónica declarada/seleccionada cuando el informe los ofrezca. Distingue el resultado del índice de **Probar URL publicada**, que solo evalúa el estado actual y no demuestra inclusión. Si solicitas indexación después de corregir errores, registra la solicitud aparte y espera la resolución sin prometer plazos. [Inspección oficial](https://support.google.com/webmasters/answer/9012289?hl=en).

## 3. Bing Webmaster Tools: pasos personales

1. Inicia sesión personalmente en [Bing Webmaster Tools](https://www.bing.com/webmasters/). Comprueba sitios existentes y permisos. Puedes añadir el sitio manualmente o, después de verificar Google, estudiar la importación desde Search Console. Revisa y acepta personalmente los permisos que solicite la importación; no presupongas que importa históricos, estados del índice o que evita toda comprobación posterior.
2. Añade la URL completa `https://sencif.github.io/sencif-web/` y comprueba el alcance que efectivamente acepta Bing. Si el servicio la normaliza al origen o exige un archivo en la raíz del origen, detente y registra la limitación: disponer del repositorio de proyecto no acredita control de `https://sencif.github.io/`. No crees una propiedad más amplia ni alteres DNS por suposición.
3. Si Bing ofrece **Meta tag authentication** para la portada registrada, copia la etiqueta auténtica `msvalidate.01` a su `<head>` en [docs/index.html](../../../docs/index.html), conservando la de Google. Prepara y revisa el cambio local. Publica únicamente con autorización expresa y comprueba el token servido en la URL registrada antes de pulsar **Verificar**. Si ofrece `BingSiteAuth.xml`, úsalo solo si puedes servir el archivo original en la URL exacta que indique el servicio; confirma que esa ruta corresponde a la raíz del proyecto. No se ha generado un XML falso ni se presupone que una ruta bajo el prefijo sirve para verificar el origen. [Métodos oficiales](https://www2.bing.com/webmasters/help/add-and-verify-site-12184f8b), [guía oficial de inicio](https://blogs.bing.com/webmaster/2025/6/Start-Using-Bing-Webmaster-Tools-to-Improve-Your-Site-Visibility/).
4. Conserva la confirmación de propiedad o del acceso concedido, con fecha, alcance y método. Si el token está publicado pero Bing aún no confirma, registra solamente **publicado, pendiente de confirmación**.
5. En **Sitemaps**, comunica la URL completa del sitemap y guarda el resultado, fecha de procesamiento y errores que muestre el servicio. La lectura no garantiza inclusión. Esta operación se realizará personalmente después de disponer de la propiedad; no se ha enviado el sitemap desde esta iteración. [Ayuda de Bing](https://www.bing.com/webmasters/help).
6. En **URL Inspection**, inspecciona las doce canónicas del inventario y conserva estado en Bing, motivos o problemas que estén disponibles y fecha de consulta. Distingue el estado del índice de una consulta en vivo. [Inspección oficial](https://www.bing.com/webmasters/help/url-inspection-55a30305).

## 4. Medición inicial de rendimiento

Una vez que cada servicio ofrezca datos, crea una copia fechada del registro inicial para cada sesión. No sobrescribas la evidencia anterior. Para cada buscador registra:

- Fuente e informe, propiedad/permiso confirmado, fecha de consulta y última fecha disponible en la fuente.
- Inicio y fin inclusivos del período, zona horaria del informe si se conoce, tipo de búsqueda o fuente de tráfico, país y dispositivo. Si un filtro o métrica no está disponible, utiliza `no_ofrecido`, con explicación. `todos` es un filtro real; `null` significa que aún no se ha aplicado o consultado.
- URLs y consultas tal como aparecen, dimensión y nivel de agregación (propiedad, página, consulta o combinación). Conserva exportaciones separadas por dimensión; no presupongas que una exportación de consultas contiene cada combinación consulta/página.
- Impresiones, clics, CTR y posición media cuando el servicio los ofrezca, con unidades. Conserva los valores originales. No promedies posiciones o CTR de filas para reconstruir totales; un CTR calculado solo se deriva de clics/impresiones del mismo ámbito y se identifica como calculado.
- Estado de indexación por URL y razones de exclusión. Las métricas de rendimiento no sustituyen ese estado.

En Google abre **Rendimiento → Resultados de búsqueda**, activa las cuatro métricas, elige tipo **Web**, un período absoluto con datos procesados y registra los filtros. Exporta las vistas de **Consultas** y **Páginas**, y país/dispositivo cuando sean necesarios para reproducir el análisis. Google permite exportar informes; las consultas anonimizadas y los límites de tablas pueden impedir que las filas sumen el total. La posición es una media, no una posición universal. [Informe](https://support.google.com/webmasters/answer/7576553?hl=en-GB), [filtros y comparación](https://support.google.com/webmasters/answer/17011165?hl=en), [definición de métricas](https://support.google.com/webmasters/answer/7042828?hl=en).

En Bing abre **Search Performance**, elige **Web** para la comparación de búsquedas web y registra la fuente seleccionada. Descarga los datos de **Keywords** y **Pages** y los desgloses disponibles. No combines Web con Chat u otras fuentes al comparar períodos ni presupongas que todas ofrecen posición media o consultas. Conserva la disponibilidad efectiva de columnas y filtros: la ayuda de Bing contiene diferencias entre su texto y tabla sobre posición en Chat, por lo que manda la fuente seleccionada y el informe observado. Bing advierte que puede tardar en mostrar datos y que no ofrece rendimiento retroactivo anterior al alta. [Informe oficial](https://www.bing.com/webmasters/help/search-performance-c680da36).

Segmentación a aplicar sobre consultas realmente exportadas, conservando el texto original y anotando la regla utilizada:

| Grupo | Regla y ejemplos para revisar |
|---|---|
| Marca | Contiene `sencif`, sin distinguir mayúsculas; por ejemplo `Sencif` o `Sencif framework`. Se permite una etiqueta adicional de categoría si concurren ambos conceptos. |
| Categoría | Describe el ámbito: `framework de desarrollo de software con agentes de IA`, `desarrollo dirigido por intenciones`, `intention-driven software development`, `AI agent software development framework`. Son ejemplos de clasificación, no consultas observadas. |
| Posible confusión | Solo cuando una consulta observada contenga `sensif` o `sensify`, o haya otro indicio documentado; guarda contexto y evita concluir qué pretendía la persona. Estas denominaciones no se utilizan como alias en la web. |
| Otras | Consultas que no encajan en las reglas anteriores. Las consultas omitidas por el proveedor no se clasifican ni se reconstruyen. |

Para separar idiomas usa las URLs de las páginas, no el idioma aparente de las consultas. Conserva también una vista total sin filtros de consulta como referencia. Las búsquedas manuales son opcionales: anota buscador, consulta exacta, fecha, país aproximado, idioma, dispositivo y contexto de sesión. No acreditan una cobertura exhaustiva del índice ni sustituyen estos informes.

## 5. Repetir y comparar

Repite manualmente la extracción cuando existan datos suficientes; no se ha creado una automatización. Compara, por ejemplo, dos intervalos consecutivos de 28 días completos, dentro del historial realmente disponible y excluyendo días provisionales. Guarda fechas absolutas para que no dependan del momento de abrir el informe. Si aún no hay 56 días comparables, registra la comparación pendiente y conserva la primera ventana disponible sin rellenar días ausentes.

Mantén el mismo buscador, propiedad, fuente de tráfico/tipo Web, dimensión, agregación, filtro de páginas, grupo de consultas, país, dispositivo y zona horaria. Anota cualquier cambio de definición o cobertura. Contrasta cada métrica dentro de su buscador; no sumes ni interpretes como equivalentes las posiciones de Google y Bing. Una posición media menor suele representar una posición más alta, pero la mezcla de consultas puede cambiar la media.

Registra diferencia absoluta y relativa solo donde haya dos valores comparables; si el valor anterior es cero, la variación porcentual no está definida. La ausencia de filas no demuestra cero búsquedas. Explica consultas anonimizadas, límites de exportación, retrasos, períodos provisionales y filtros ausentes. Si solo existe un período, no presentes una tendencia.

Mantén en cada registro un historial de cambios con fecha local de preparación, fecha de publicación confirmada y referencia al commit cuando exista. Para esta iteración el cambio es «títulos, descripciones e introducciones bilingües precisados»; su fecha de publicación sigue desconocida. Las variaciones posteriores pueden coincidir con este cambio sin demostrar causalidad.

## 6. Conservar evidencia y cerrar lo pendiente

El [registro inicial JSON](artifacts/medicion-inicial.json) identifica la base, las doce URLs, ambos buscadores, estados por fase, métricas, filtros, consultas y páginas. `null` indica desconocido; listas vacías indican que no se ha incorporado ninguna observación. No deben interpretarse como resultados vacíos del buscador. Completa cada fase solo con su evidencia:

| Fase | Evidencia necesaria |
|---|---|
| Preparación local | Ruta del archivo real cambiado, método y comprobación del token auténtico |
| Publicación | Fecha autorizada y GET/código fuente del token en la URL exacta |
| Confirmación | Respuesta de Google/Bing con alcance y estado, sin datos personales innecesarios |
| Sitemap | Estado en la herramienta, fecha de envío/lectura y errores, además de su disponibilidad HTTP |
| Indexación | Inspecciones del índice fechadas por URL y motivos disponibles |
| Rendimiento | Exportaciones originales con período/filtros y fecha de extracción |

Conserva las exportaciones originales en una ubicación privada antes de revisar su contenido. En este repositorio público incorpora únicamente una copia revisada que no exponga identificadores personales de cuenta ni otros datos innecesarios. Un archivo JSON de resumen debe enlazar a la evidencia conservada; si no se publica el original, identifica su ubicación privada de forma no sensible y la limitación de revisión pública. Nunca guardes contraseñas, cookies, sesiones, claves de API o códigos de un solo uso.

Nombra los nuevos registros con fecha y buscador, por ejemplo `2026-12-30-google-medicion.json`, sustituyendo esa fecha ilustrativa por la real. En `consultas` y `paginas`, cada fila contendrá su texto/URL, grupo o idioma, métricas ofrecidas y referencia al archivo original y su ámbito. En `indexacion`, actualiza cada URL con estado, motivo, fecha de rastreo y referencia al informe cuando estén disponibles. Si una métrica no se ofrece, deja su valor `null` y explica el motivo en `limitaciones`; cero se utiliza solo si aparece así en la fuente.

La prueba en tiempo real aportada por el responsable el 2026-12-03 confirma «La URL está disponible para Google» para el XML. La causa inicial del fallo de lectura sigue desconocida; no hay un defecto XML demostrado. La continuación consiste en volver a consultar el informe de sitemaps tras los reintentos, obtener los estados del índice pendientes y conservar el primer informe de rendimiento de cada buscador cuando exista. No es necesario añadir otra etiqueta de verificación por iniciativa del agente. T-004 y los criterios externos permanecen parciales hasta completar las evidencias. No se prometen indexación inmediata, posición concreta ni aumentos garantizados de tráfico.
