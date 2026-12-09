# [Sencif Web] — Definición global del proyecto

Este documento establece las normas transversales del proyecto. Las iteraciones deben respetarlo. Las rutas indicadas son relativas al directorio de este archivo, salvo indicación contraria.

## 1. Propósito

Desarrollar el sitio web oficial de Sencif, un framework ligero de desarrollo de software dirigido por intenciones, con agentes de IA y trazabilidad basada en documentos versionados. No es una biblioteca de programación, un generador de aplicaciones ni una herramienta CLI; no añade dependencias al código de la aplicación ni impone una arquitectura, lenguaje o proveedor de IA.

El sitio tendrá como finalidad presentar el framework, explicar su filosofía y funcionamiento, facilitar su descarga e instalación y proporcionar ejemplos prácticos de utilización. Estará dirigido principalmente a desarrolladores de software y equipos de ingeniería interesados en incorporar agentes de IA a sus procesos de desarrollo.

El propio sitio se desarrollará utilizando Sencif, de modo que constituya también un ejemplo real de aplicación del framework.

Será un sitio público, estático, responsive y disponible íntegramente en inglés y español. Partirá de un proyecto nuevo, en un repositorio independiente del repositorio del framework.

Quedan fuera del alcance inicial la autenticación, las cuentas de usuario, las bases de datos, los servicios backend, los formularios que requieran procesamiento en servidor y la gestión dinámica de contenidos.

## 2. Requisitos funcionales

Los requisitos describen el alcance objetivo; pueden completarse mediante varias iteraciones.

<a id="req-001"></a>
### REQ-001 — Presentación de Sencif

Presentar de manera clara y visual qué es Sencif, qué problemas pretende resolver, a quién está dirigido y cuáles son sus principios fundamentales: sencillez, desarrollo dirigido por intenciones, participación humana, trabajo incremental, validación y trazabilidad.

La página principal permitirá acceder directamente a las explicaciones de funcionamiento, instalación y repositorio del framework.

<a id="req-002"></a>
### REQ-002 — Funcionamiento del framework

Explicar el ciclo de trabajo de Sencif, desde la definición del proyecto, la selección de la intención y la configuración de la iteración hasta la planificación, implementación, pruebas, validación y actualización del mapa de código, incluyendo la reutilización de código identificado en el mapa existente.

Representar `project-definition.md` como documento normativo transversal que orienta todas las intenciones e iteraciones, no como una fase del ciclo. Distinguir sus directrices de proyecto de las instrucciones operativas de `index.md`.

Mostrar los dos modos de ejecución: con revisión y aprobación previa del plan (`first-work-plan=true`) y ejecución continua (`first-work-plan=false`). Explicar el papel de `approved-plan`, que controla el usuario en el modo de aprobación previa, sin presentar la aprobación como obligatoria en ambos modos. Utilizar diagramas y ejemplos documentales para explicar el proceso y distinguir el trabajo del agente de las decisiones del usuario.

<a id="req-003"></a>
### REQ-003 — Descarga, instalación y primeros pasos

Facilitar el acceso al repositorio oficial público de Sencif y a su primera release, ya publicada en GitHub Releases, así como a futuras releases y paquetes de distribución cuando estén disponibles. Las direcciones oficiales y la secuencia de publicación se establecen en el apartado 8.

Explicar cómo incorporar el framework a un proyecto nuevo o existente, conservando el repositorio Git del proyecto, y cómo comenzar la primera iteración. Identificar los prerrequisitos reales y las herramientas opcionales. Explicar la conservación de la licencia y la política de marca de Sencif, la adaptación o retirada de sus ejemplos y la configuración de la primera intención e iteración. Diferenciar las dependencias del proyecto de las herramientas necesarias para ejecutar el procedimiento de Sencif.

No duplicar los paquetes de distribución en el repositorio web ni presentar enlaces ficticios como operativos.

<a id="req-004"></a>
### REQ-004 — Estructura documental

Explicar la finalidad de `AGENTS.md`, `.agents`, la definición del proyecto, el catálogo de intenciones, la configuración y documentación de las iteraciones y el mapa de código, de acuerdo con la versión de Sencif que se documente.

Mostrar ejemplos representativos de los documentos y sus relaciones, incluyendo `*.plan.md`, `*.tasks.md`, `*.validation.md`, `artifacts/` y `code-map.md`. Explicar la jerarquía de trazabilidad requisito (`REQ-XXX`) → caso de uso (`UC-XXX`) → tarea (`T-XXX`) → código asociado, los enlaces navegables y la función de los diagramas de componentes y secuencia asociados a cada tarea completada. Evitar reproducir innecesariamente la documentación normativa completa.

<a id="req-005"></a>
### REQ-005 — Skills de apoyo

Presentar las skills disponibles en Sencif, explicar su propósito, cuándo utilizarlas y cómo invocarlas cuando proceda.

La versión de referencia suministrada incluye `project-definition`, `environment`, `intention`, `documentation` y `trace`. Explicar que las skills son opcionales y que su forma de invocación depende del agente: sus nombres funcionales no son comandos de terminal registrados automáticamente. Diferenciar la exportación documental de `documentation` de la consulta de trazabilidad de solo lectura de `trace`.

Distinguir las capacidades efectivamente disponibles de las previstas para futuras versiones.

<a id="req-006"></a>
### REQ-006 — Ejemplos prácticos

Mostrar ejemplos de utilización de Sencif que permitan comprender la relación entre una intención, su planificación, las tareas técnicas, las pruebas y el código implementado.

Incluir un ejemplo real basado en el propio desarrollo del sitio web, con acceso a sus artefactos públicos relevantes en GitHub. Distinguir los ejemplos ilustrativos de los resultados efectivamente implementados y verificados.

<a id="req-007"></a>
### REQ-007 — Internacionalización

Ofrecer todo el contenido propio del sitio en inglés y español, incluyendo la navegación, los textos, los mensajes, las ayudas, los diagramas que contengan texto explicativo y los metadatos descriptivos.

El visitante podrá cambiar de idioma en cualquier momento mediante un selector visible y accesible. Cada versión tendrá una URL propia y enlazará con su equivalente en el otro idioma; cuando sea viable, se conservará la sección que se está consultando.

El inglés será el idioma predeterminado de la página principal. Ambas versiones deberán mantener equivalencia funcional y semántica. No se exigirá traducir los identificadores técnicos, los nombres de archivos ni los fragmentos de código cuando ello altere su significado.

<a id="req-008"></a>
### REQ-008 — Navegación y acceso a recursos oficiales

Permitir acceder a las diferentes secciones del sitio, al repositorio oficial del framework, a sus versiones publicadas y a la documentación de referencia mediante enlaces claramente identificados.

La navegación principal estará disponible en escritorio y dispositivos móviles. Los recursos que aún no estén publicados se identificarán como pendientes o se omitirán hasta que estén disponibles.

<a id="req-009"></a>
### REQ-009 — Independencia del agente y del contexto conversacional

Explicar y destacar la independencia del agente de IA y del contexto conversacional como principios fundamentales y diferenciados de Sencif.

**Independencia del agente:** el desarrollo de un mismo proyecto podrá continuar utilizando diferentes agentes, modelos y proveedores de IA, siempre que dispongan de las capacidades necesarias para interpretar y ejecutar las instrucciones del framework. Distinguir esta propiedad de la independencia respecto a la tecnología utilizada para implementar el proyecto.

**Independencia del contexto conversacional:** la continuidad del desarrollo no dependerá de conservar las conversaciones anteriores con los agentes. El conocimiento relevante del proyecto se mantendrá en sus documentos y artefactos versionados junto al código fuente, permitiendo recuperar selectivamente el contexto necesario para cada actividad. Las decisiones o hechos que no se documenten no se recuperarán automáticamente.

Explicar las ventajas de estos principios:

- Sustitución de agentes y modelos de IA durante el desarrollo.
- Continuidad del trabajo entre sesiones independientes y tras períodos de inactividad.
- Menor dependencia del historial conversacional y de la ventana de contexto mediante la consulta selectiva de los artefactos pertinentes.
- Conservación y consulta de la trazabilidad independientemente del agente utilizado.
- Transferencia del conocimiento entre personas y agentes de IA.

Ambos principios deberán tener presencia destacada en la página principal, junto a los tres principios actualmente destacados (desarrollo documental, iterativo y trazable). Desarrollar sus explicaciones mediante ejemplos y diagramas en las páginas especializadas correspondientes, reutilizando las existentes cuando su responsabilidad lo justifique. Mostrar cómo agentes y sesiones diferentes pueden continuar un mismo proyecto consultando su definición global, intenciones, planes, tareas, validaciones, mapa de código y código fuente y pruebas. Todos los contenidos y diagramas explicativos estarán disponibles en inglés y español.

Distinguir los ejemplos ilustrativos de la evidencia real. No presentar la independencia del contexto conversacional como ausencia de necesidad de contexto, ni la independencia del agente como garantía de compatibilidad universal o equivalencia de capacidades entre herramientas. No garantizar resultados idénticos entre agentes ni recuperación de información que no se haya registrado.

<a id="req-010"></a>
### REQ-010 — Visibilidad en buscadores (SEO)

Preparar el sitio para facilitar el descubrimiento, rastreo e indexación de sus páginas públicas por los diferentes buscadores, incluidos Google y Bing, y favorecer que las personas interesadas en Sencif y en el desarrollo de software dirigido por intenciones puedan encontrar su contenido en inglés y español.

Reforzar la identificación inequívoca de Sencif como framework de desarrollo de software con agentes de IA, dirigido por intenciones y con trazabilidad documental. Mantener coherentes el nombre, la descripción, los títulos, los encabezados, los metadatos y los enlaces a sus recursos oficiales en ambos idiomas, facilitando su diferenciación respecto a otras entidades con denominaciones similares, como Sensif y Sensify. Estas denominaciones no se utilizarán como nombres alternativos de Sencif ni se les atribuirán relaciones, capacidades o afiliaciones no verificadas. No será necesario mencionarlas en el contenido público para establecer la identidad propia del framework.

Cada página deberá comunicar claramente su tema mediante contenido descriptivo, títulos y descripciones propios de su idioma y una estructura semántica comprensible. Las páginas estarán conectadas mediante enlaces navegables y permitirán identificar sus versiones lingüísticas equivalentes, conforme a REQ-007 y a las directrices de SEO del apartado 4.

Las páginas publicadas que deban aparecer en buscadores tendrán URLs canónicas coherentes con la URL pública indicada en el apartado 8 y estarán incluidas en un sitemap accesible y actualizado. No deberán existir bloqueos involuntarios al rastreo o a la indexación de ese contenido. El contenido esencial seguirá siendo accesible sin ejecutar JavaScript.

La validación comprobará los metadatos de cada página, los enlaces internos, la correspondencia entre idiomas, las URLs canónicas, el sitemap y la ausencia de restricciones involuntarias de indexación. El sitio ya está publicado: las comprobaciones que requieran el alojamiento público se realizarán sobre la web existente, sin requerir una nueva autorización de publicación, y se distinguirán de las verificaciones locales. Se contrastará el contenido publicado con el incremento que se valida; cualquier diferencia o comprobación fallida o no ejecutada se registrará sin darla por superada. El cumplimiento de este requisito acredita la preparación técnica y documental para los buscadores; la indexación efectiva y la posición en sus resultados dependen de cada buscador.

<a id="req-011"></a>
### REQ-011 — Seguimiento de indexación y posicionamiento

Proporcionar al responsable del proyecto mecanismos y un procedimiento documentado para conocer y evaluar la indexación y el posicionamiento del sitio, inicialmente en Google y Bing, mediante sus herramientas para propietarios de sitios. Este seguimiento será una actividad de gestión del proyecto y no requerirá cuentas de visitantes, un panel público ni servicios backend propios.

Permitir preparar y comprobar la verificación de propiedad o los permisos de acceso correspondientes a la URL pública del sitio, comunicar su sitemap y consultar el estado de indexación de las páginas y los motivos de exclusión o errores disponibles. Diferenciar la disponibilidad pública, la posibilidad técnica de rastreo e indexación y la inclusión efectiva en el índice de cada buscador. Registrar por separado la preparación local de los mecanismos, su publicación y la confirmación obtenida del servicio externo; no dar por verificada una propiedad ni por enviado un sitemap sin evidencia.

Permitir consultar y conservar evidencias de las consultas y páginas que generan visibilidad, con impresiones, clics, tasa de clics (CTR) y posición media cuando el buscador ofrezca esas métricas. Diferenciar las búsquedas de marca, como «Sencif», de las relacionadas con su categoría y propuesta, como «framework de desarrollo de software con agentes de IA» y sus equivalentes en inglés. Examinar los indicios de confusión con denominaciones similares cuando existan datos observables, sin deducir la intención del visitante únicamente de una consulta.

Establecer una medición inicial con los datos disponibles y permitir repetirla y comparar períodos equivalentes. Registrar buscador, fuente, fecha de consulta, período analizado, consultas, páginas y filtros aplicados, incluidos país y dispositivo cuando proceda; distinguir las versiones inglesa y española mediante sus URLs. Documentar los cambios relevantes del sitio para contextualizar su evolución sin atribuirles automáticamente una relación causal con las variaciones observadas.

Identificar expresamente la falta de acceso, los datos aún no disponibles, los retrasos, las limitaciones de cobertura y las métricas no ofrecidas; no confundir ausencia de datos con valores cero ni presentar la posición media como una posición fija o universal. Las búsquedas manuales podrán aportar observaciones con fecha y contexto, pero no sustituirán los informes de los buscadores ni se utilizarán como prueba exhaustiva de indexación.

La validación comprobará que el procedimiento puede ejecutarse y que las consultas y evidencias disponibles permiten evaluar la evolución. Si faltan permisos, una publicación autorizada o datos externos, registrar el seguimiento como parcial y detallar lo pendiente. No exigir ni prometer una posición concreta, indexación inmediata o mejoras garantizadas para considerar operativos los mecanismos de seguimiento.

<a id="req-012"></a>
### REQ-012 — Acceso al repositorio y participación de la comunidad

Incorporar en la cabecera de todas las páginas del sitio, tanto en inglés como en español, un botón de GitHub que enlace al repositorio oficial de Sencif: `https://github.com/Sencif/Sencif`. El botón mostrará dinámicamente el número de estrellas del repositorio para facilitar su descubrimiento y apoyar la participación de la comunidad.

Integrar el botón con la identidad visual y la navegación existentes, adaptarlo a dispositivos móviles y cumplir los objetivos de accesibilidad establecidos en el apartado 4. Si el contador de estrellas no está disponible, el botón deberá seguir ofreciendo un enlace funcional al repositorio.

<a id="req-013"></a>
### REQ-013 — Comparación con otros frameworks de desarrollo con agentes de IA

Incorporar una sección especializada que permita comparar Sencif con otros frameworks de desarrollo de software mediante agentes de IA. La comparación utilizará criterios explícitos y aplicados de forma coherente, distinguirá los datos verificables de las valoraciones y permitirá entender el alcance y las limitaciones de cada criterio.

Para cada framework analizado, identificar las versiones evaluadas, la fecha de revisión y las fuentes oficiales que sustentan las afirmaciones y valoraciones. Mantener el contenido en inglés y español, conforme a REQ-007, y permitir acceder a la sección desde la navegación principal, conforme a REQ-008.

Organizar el contenido de manera que se puedan actualizar las comparaciones e incorporar frameworks y criterios sin rehacer la sección. No presentar versiones, fuentes, resultados o valoraciones como actuales si no se han revisado; identificar la fecha de revisión para que el visitante pueda valorar la vigencia de la información.

## 3. Conceptos principales

- **Sencif:** framework que gobierna el desarrollo de software mediante intenciones e iteraciones asistidas por agentes de IA.
- **Definición del proyecto:** documento transversal que establece el propósito, los requisitos y las directrices del proyecto.
- **Intención:** unidad documental que describe la funcionalidad o el resultado que se desea alcanzar.
- **Iteración:** unidad de trabajo mediante la que se desarrolla y valida un incremento.
- **Mapa de código:** documento de trazabilidad que relaciona requisitos, casos de uso, tareas y código implementado, según las reglas del framework.
- **Skill:** procedimiento de apoyo para realizar una actividad concreta siguiendo instrucciones especializadas.
- **Visitante:** persona que consulta el sitio sin necesidad de registro o autenticación.
- **Indexación:** inclusión de una página en el índice de un buscador; se distingue de su accesibilidad y de la posibilidad técnica de indexarla.
- **Posicionamiento:** presencia y posición observadas en los resultados para determinadas consultas y condiciones; pueden variar entre buscadores, períodos, países y dispositivos.

El sitio no sustituye los documentos normativos del framework. Las explicaciones publicadas deberán contrastarse con `AGENTS.md`, `.agents/index.md`, las plantillas, las skills, el README y las políticas de licencia y marca de la versión de Sencif que describan. No atribuir al README una autoridad normativa superior a `index.md`.

## 4. Calidad y seguridad

- **Sencillez:** evitar dependencias, abstracciones y procesos de construcción que no aporten un beneficio concreto.
- **Diseño visual:** imagen profesional, moderna y minimalista, orientada a un público técnico. Mantener una identidad visual coherente en ambas lenguas y respetar la política de marca de Sencif (`TRADEMARK.md` de la distribución). El nombre y el logotipo no se presentarán como marca registrada sin evidencia.
- **Adaptabilidad:** garantizar una presentación y navegación adecuadas en móviles, tabletas y ordenadores, sin desplazamiento horizontal involuntario.
- **Accesibilidad:** utilizar HTML semántico, navegación por teclado, foco visible, contraste adecuado, textos alternativos y etiquetas de idioma. Adoptar WCAG 2.2 AA como objetivo verificable.
- **Rendimiento:** minimizar el peso de los recursos y las solicitudes de red; preferir SVG y recursos locales optimizados. El contenido esencial debe estar disponible sin ejecutar JavaScript.
- **Compatibilidad:** comprobar el funcionamiento en navegadores modernos basados en Chromium, Firefox y WebKit, cuando los entornos de prueba estén disponibles.
- **SEO:** aplicar REQ-010 mediante títulos, descripciones, encabezados semánticos y enlaces alternativos `hreflang` adecuados a cada idioma. Incorporar URLs canónicas propias de cada versión y un sitemap coherentes con la URL pública indicada en el apartado 8.
- **Identidad en buscadores:** describir de forma consistente el framework y sus recursos oficiales. Si se incorporan datos estructurados, deberán representar hechos verificables, concordar con el contenido visible y utilizar tipos adecuados a la entidad descrita, sin inventar una organización, perfiles o relaciones. Comprobar la aplicabilidad de las funciones del buscador a la URL publicada, incluidas sus restricciones para sitios alojados en subdirectorios.
- **Evaluación de visibilidad:** aplicar REQ-011 mediante evidencias fechadas y comparables, diferenciando las comprobaciones técnicas del sitio de los datos de indexación y rendimiento proporcionados por cada buscador.
- **Privacidad y seguridad:** no incluir secretos, rastreadores, cookies no necesarias ni servicios de terceros que recopilen datos de visitantes sin una decisión expresa. Publicar mediante HTTPS.
- **Mantenibilidad:** separar contenido, presentación y comportamiento; compartir estilos y recursos entre idiomas. Mantener sincronizados los cambios de contenido y comprobar los enlaces internos y los recursos publicados.
- **Exactitud documental:** no atribuir a Sencif funcionalidades inexistentes ni presentar como realizadas pruebas, implementaciones o publicaciones pendientes. Revisar el contenido contra los documentos oficiales de la versión correspondiente.

## 5. Tecnología

- HTML5 para la estructura semántica y el contenido.
- CSS3 nativo, incluyendo Flexbox, Grid, media queries y propiedades personalizadas cuando resulten útiles.
- JavaScript nativo exclusivamente para interacciones que no puedan resolverse adecuadamente mediante HTML y CSS.
- SVG para iconos, logotipos y diagramas vectoriales. PlantUML operativo, con generación de SVG, como herramienta de desarrollo requerida por Sencif para los artefactos de cada tarea completada. Los diagramas divulgativos de la web podrán utilizar PlantUML u otros recursos gráficos adecuados.
- Playwright CLI (`playwright-cli`) o una invocación local compatible para las comprobaciones de navegador. Verificar su funcionamiento mediante la skill `environment` antes de confiar en sus resultados. Podrán utilizarse herramientas auxiliares de validación de HTML, accesibilidad y enlaces si aportan valor verificable.
- Git y GitHub para el control de versiones y la publicación del código fuente.
- GitHub Pages como plataforma inicial de alojamiento estático.
- Herramientas para propietarios de sitios de los buscadores, como Google Search Console y Bing Webmaster Tools, para verificar la propiedad, consultar la indexación y evaluar el rendimiento de búsqueda conforme a REQ-011. Su utilización no añadirá dependencias de ejecución, scripts de seguimiento ni cookies al sitio. La selección del método de verificación respetará el alojamiento y los permisos efectivos del responsable.

No utilizar frameworks de frontend como React, Angular, Vue o Blazor, ni frameworks CSS como Bootstrap o Tailwind. No incorporar backend, base de datos, gestor de contenidos ni pipeline de compilación para publicar el sitio. Las herramientas de desarrollo y pruebas podrán tener sus propias dependencias, sin incorporarlas a los archivos públicos ni convertirlas en requisitos de ejecución de la web.

Si en el futuro el volumen de contenido justifica un generador estático o un sistema de plantillas, su adopción requerirá revisar expresamente esta definición.

## 6. Arquitectura

- Arquitectura de sitio web estático: documentos HTML y recursos servidos por el alojamiento y ejecutados o interpretados directamente por el navegador.
- Separar los contenidos HTML de los estilos CSS y del comportamiento JavaScript. Evitar estilos y scripts embebidos cuando puedan mantenerse como recursos independientes.
- Utilizar una identidad visual y una hoja de estilos común a las dos versiones lingüísticas. Compartir imágenes, iconos y demás recursos independientes del idioma.
- Mantener documentos HTML independientes para inglés y español. No cargar ni traducir el contenido principal dinámicamente en el navegador.
- Publicar exclusivamente los recursos web contenidos en `../docs/`, manteniendo los documentos internos de Sencif, las herramientas y las pruebas fuera de esa raíz de publicación.
- La entrada inglesa estará en `../docs/index.html` y la española en `../docs/es/index.html`. Los recursos compartidos se localizarán en `../docs/assets/`. Los enlaces y referencias a recursos deberán funcionar tanto en local como bajo el prefijo de ruta del proyecto en GitHub Pages.
- Los recursos de diseño y especificación visual se conservarán en `./resources/` (dentro de `.agents`), separados de los recursos de implementación de `../docs/assets/`. No formarán parte de la publicación web.
- El repositorio de Sencif Web contendrá el código fuente del sitio y la carpeta `.agents` completa, incluidos todos los documentos y artefactos desarrollados mediante Sencif. Los artefactos que se deseen mostrar al visitante se enlazarán desde GitHub o se publicarán explícitamente como contenido seleccionado; no se expondrá automáticamente toda la carpeta `.agents` en la raíz de publicación del sitio.
- No crear capas, servicios, interfaces ni estructuras propias de una aplicación empresarial cuando no exista una responsabilidad real que los justifique. Crear únicamente los archivos necesarios en cada incremento.
- La arquitectura de ejemplo SimpleCalc incluida en la distribución (`./arch.puml` y `./arch.svg`) no es aplicable al sitio: retirarla al adaptar la plantilla. No se exige un diagrama global adicional para esta arquitectura estática; esto no exime de generar los diagramas por tarea requeridos por Sencif.

### Organización de las páginas

Organizar el sitio en documentos HTML independientes, agrupados por responsabilidad funcional y contenido.

La página principal (`index.html`) presentará el framework y ofrecerá acceso a las páginas especializadas. No concentrar toda la documentación y las funcionalidades del sitio en un único documento HTML.

Mantener una estructura de páginas equivalente para los idiomas inglés y español, compartiendo estilos, scripts y recursos gráficos independientes del idioma. Mantener coherentes la navegación, la cabecera y el pie de página. Inicialmente se admite la duplicación del marcado común para no introducir dependencias ni mecanismos de carga dinámica innecesarios.

Crear nuevas páginas únicamente cuando el contenido y la responsabilidad funcional lo justifiquen. No generar anticipadamente páginas vacías correspondientes a requisitos todavía no implementados.

### Recursos de referencia visual

El responsable del proyecto ha aprobado el 28 de noviembre de 2026 la reconstrucción vectorial del logotipo de Sencif y los dos mockups actualizados de la página principal. Estas son las únicas referencias visuales definitivas de implementación; descartar todas las variantes anteriores:

- `./resources/landing-desktop.png`: diseño de referencia para escritorio.
- `./resources/landing-mobile.png`: diseño de referencia para dispositivos móviles.

La identidad visual se basa en el logotipo aprobado (una S continua con cinco elementos interiores). Los recursos vectoriales y la guía de marca se encuentran en `./resources/brand/`: [brand.md](./resources/brand/brand.md), `sencif-logo.svg`, `sencif-logo-dark.svg`, `sencif-icon.svg` y `favicon.ico`. Utilizar estos recursos como fuente de la marca y copiar únicamente los necesarios a `../docs/assets/` durante la implementación, sin redibujarlos ni generar variantes por iniciativa del agente. Los recursos de marca y los mockups de referencia tienen responsabilidades diferentes.

El diseño deberá incluir el selector de idioma en escritorio y móvil y representar correctamente el idioma activo. El diagrama resumido del mockup es conceptual: `project-definition.md` deberá aparecer como referencia transversal de todo el ciclo y no como una fase más. En móvil, las conexiones deberán expresar inequívocamente esa misma relación transversal, sin confundirse con el retorno de la iteración. La explicación detallada del flujo deberá satisfacer REQ-002, incluyendo ambos modos de ejecución. La composición propuesta no sustituye la revisión de accesibilidad.

Los mockups aprobados y referenciados en este documento deberán consultarse al planificar, implementar y validar las intenciones que afecten a la interfaz correspondiente. Servirán de referencia para la composición, jerarquía visual, navegación, tipografía, colores y distribución de los elementos.

El diseño será común a las versiones inglesa y española y deberá adaptarse a las diferencias de longitud de sus textos. Los mockups no sustituyen los requisitos funcionales ni obligan a implementar elementos ajenos al alcance de la intención en curso.

Si un recurso todavía no existe, no se considerará aprobado ni se inventará su contenido. Si una intención requiere un recurso visual pendiente, se identificará esta circunstancia durante la planificación. Las discrepancias relevantes entre los mockups aprobados y los requisitos deberán comunicarse antes de modificar el diseño de referencia.

## 7. Desarrollo incremental

El desarrollo se realizará utilizando Sencif mediante incrementos funcionales verticales asociados a los requisitos, conforme al procedimiento normativo de [index.md](./index.md).

La documentación interna de este proyecto se redactará en español, sin que ello obligue a traducir los archivos normativos del framework ni a duplicar los documentos de trabajo. La web pública será bilingüe conforme a REQ-007. Se mantendrán los identificadores técnicos, nombres de archivos, rutas y claves de configuración establecidos por Sencif.

En las tareas sobre HTML, CSS y otros recursos estáticos, los enlaces de trazabilidad y los diagramas de componentes y secuencia representarán los elementos reales y las interacciones efectivas del navegador o de las herramientas de desarrollo y pruebas. No se inventarán clases, métodos, servicios ni llamadas para satisfacer los diagramas. Se aplicarán las obligaciones de generación y verificación de PlantUML y SVG definidas en `index.md`.

Cada incremento deberá entregar una versión navegable y verificable del sitio. Las funcionalidades y contenidos visibles que se incorporen deberán estar disponibles en ambos idiomas antes de considerarlos completos.

Se realizarán las comprobaciones correspondientes a los cambios introducidos y las pruebas de regresión necesarias sobre las funcionalidades existentes. Las pruebas abarcarán, cuando corresponda, la navegación, el cambio de idioma, la presencia de contenidos equivalentes, los enlaces, la carga de recursos, la adaptabilidad y la accesibilidad.

Cuando una iteración afecte a la interfaz web, utilizar Playwright CLI o su invocación local compatible. Ejecutar las comprobaciones de navegación e interacción y obtener snapshots o capturas cuando aporten evidencia. Si alguna comprobación no es viable, registrar su limitación sin declararla superada.

La identidad visual, la navegación y los contenidos evolucionarán incrementalmente. No será necesario implementar todos los apartados para disponer de una primera versión funcional.

## 8. Despliegue

El sitio está publicado en GitHub Pages desde el repositorio independiente de Sencif Web, utilizando la carpeta `docs` de la rama de publicación configurada. No se requerirá un servidor de aplicaciones ni la compilación del código fuente. La publicación no dependerá de Jekyll; se utilizará `.nojekyll` en la raíz de publicación cuando corresponda.

Cada incremento deberá poder ejecutarse localmente mediante un servidor HTTP estático sencillo. La web deberá funcionar tanto bajo una ruta de proyecto de GitHub Pages como bajo un dominio propio si se configura posteriormente.

### Repositorios oficiales

- **Sencif:** `https://github.com/Sencif/Sencif.git` (URL Git); página del repositorio: `https://github.com/Sencif/Sencif`. El repositorio es público.
- **Sencif Web:** `https://github.com/Sencif/sencif-web.git` (URL Git); página del repositorio: `https://github.com/Sencif/sencif-web`. Contendrá el código fuente del sitio y toda la documentación y los artefactos generados con Sencif en `.agents`.
- **Releases de Sencif:** la primera release está publicada en la sección de GitHub Releases del repositorio oficial (`https://github.com/Sencif/Sencif/releases`). Las releases posteriores y los paquetes concretos se enlazarán cuando estén disponibles y se hayan verificado.

La URL pública del sitio es `https://sencif.github.io/sencif-web/`. El responsable del proyecto confirma el 1 de diciembre de 2026 que la web ya está publicada. Esta confirmación permite continuar las comprobaciones públicas; los resultados efectivos se documentarán en la validación de la iteración correspondiente.

### Secuencia de publicación

La primera release de Sencif ya está publicada y disponible en la sección de Releases del repositorio oficial. El desarrollo de Sencif Web y su validación local pueden continuar con independencia de releases posteriores. Los enlaces a versiones o paquetes concretos se incorporarán y verificarán cuando estén disponibles; no se presentará ninguna descarga como operativa sin comprobarla. Los repositorios que sean públicos podrán presentarse como accesibles una vez verificados sus enlaces.

Las futuras actualizaciones públicas requerirán autorización expresa del responsable del proyecto. Las comprobaciones de solo lectura sobre la web ya publicada, incluidas las necesarias para completar la validación pública de la iteración 8, pueden ejecutarse sin solicitar una nueva autorización de publicación. Antes de publicar actualizaciones se verificará la disponibilidad efectiva de los repositorios, los enlaces de descarga que se anuncien y los recursos públicos. No se inventarán URLs de versiones ni dominios.

Los mecanismos de verificación para buscadores se limitarán a la URL o propiedad que el responsable pueda acreditar, sin presuponer control sobre el dominio compartido de GitHub Pages. Las cuentas y los permisos de las herramientas externas se gestionarán fuera del sitio; no se almacenarán credenciales ni secretos en el repositorio. La preparación de archivos o metadatos de verificación no acreditará por sí sola su activación en el servicio externo ni autorizará una actualización pública. Los resultados y las limitaciones del seguimiento de REQ-011 se conservarán en la documentación interna de la iteración correspondiente.





