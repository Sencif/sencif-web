# Intención: Portada bilingüe de Sencif

## 1. Intención

Ofrecer a las personas visitantes una portada pública, clara y bilingüe de Sencif que explique qué es el framework, a quién se dirige y cuáles son sus principios principales, y que facilite el acceso a los recursos oficiales. Esta intención especifica una mejora de la composición de marca de las cabeceras: utilizar la S gráfica como inicial de «Sencif», seguida por el texto «encif» y el punto azul final. La mejora se aplicará a todas las páginas públicas en inglés y español, tanto en escritorio como en móvil, manteniendo «Sencif» como nombre accesible completo. Su implementación se realizará posteriormente en la iteración 10.

Esta intención cubre parcialmente [REQ-001](../../project-definition.md#req-001), [REQ-007](../../project-definition.md#req-007) y [REQ-008](../../project-definition.md#req-008). La explicación detallada del funcionamiento según [REQ-002](../../project-definition.md#req-002), la estructura documental, las skills, los ejemplos y la instalación quedan fuera de este alcance. Las secciones previstas para esos contenidos permanecen visibles como «Próximamente», sin enlazar a destinos inexistentes. El repositorio oficial es público y no debe mostrarse como privado ni con acceso restringido.

## 2. Contexto del dominio

- Sencif es un framework ligero de desarrollo de software dirigido por intenciones, con agentes de IA, trabajo incremental y trazabilidad documental. El público principal son desarrolladores y equipos de ingeniería.
- El sitio es público y estático. La persona visitante no necesita autenticarse.
- Las páginas de contenido en inglés se sirven desde docs/ y las españolas desde docs/es/. Mantienen contenido equivalente y permiten cambiar de idioma; sus cabeceras comparten recursos de marca.
- La S gráfica del logotipo representa la conexión y la trazabilidad e incluye cinco elementos interiores. Se conserva sin cambios su geometría, proporciones, colores, degradados y elementos interiores. El nombre se compone visualmente con ese símbolo como inicial, el texto «encif» y un punto azul final; su nombre accesible completo es «Sencif».
- sencif-logo.svg y sencif-logo-dark.svg son las variantes del logotipo para fondos claros y oscuros. sencif-icon.svg y favicon.ico representan únicamente el símbolo y quedan independientes de este cambio.
- El repositorio oficial de Sencif es público según la definición global; el enlace debe identificarlo como recurso accesible, sin avisos de acceso restringido.
- Los recursos de partida son el [mockup de escritorio](../../resources/landing-desktop.png), el [mockup móvil](../../resources/landing-mobile.png) y la [guía de marca](../../resources/brand/brand.md). Los mockups actuales muestran la composición anterior y el estado de acceso anterior del repositorio; deberán actualizarse, junto con las referencias documentales de marca afectadas, para reflejar el objetivo de esta intención. La portada puede resumir el ciclo de Sencif, pero no sustituye la explicación detallada de [REQ-002](../../project-definition.md#req-002).

## 3. Criterios de éxito

1. Existe una portada inglesa y otra española en las rutas previstas, con el idioma declarado correctamente y contenido equivalente en significado.
2. La portada explica qué es Sencif, a quién se dirige y presenta sus principios fundamentales de acuerdo con [REQ-001](../../project-definition.md#req-001).
3. La persona visitante puede identificar el idioma activo y cambiar a la portada equivalente en el otro idioma desde escritorio y móvil.
4. La composición y navegación se adaptan a escritorio y móvil siguiendo las referencias visuales aprobadas, sin perder acceso al contenido esencial ni causar desplazamiento horizontal involuntario.
5. Los elementos del resumen visual del ciclo, si se incluyen, representan project-definition.md como referencia transversal y no como una fase del ciclo.
6. Las secciones previstas para contenidos aún no implementados permanecen visibles e identificadas como «Próximamente», sin enlazar a destinos inexistentes.
7. La portada muestra el enlace al repositorio oficial público y no comunica que sea privado ni que el acceso esté restringido.
8. Todas las páginas de contenido del sitio en inglés y español muestran en su cabecera la S gráfica seguida de «encif» y del punto azul, sin una S tipográfica redundante, en escritorio y móvil.
9. El nombre accesible completo del logotipo en SVG y en las imágenes de cabecera es «Sencif».
10. El símbolo gráfico conserva exactamente su forma, proporciones, colores, degradados y cinco elementos interiores en ambas variantes del logotipo; únicamente cambia la composición del nombre gráfico.
11. Los mockups de escritorio y móvil reflejan la composición actualizada y el estado público del repositorio, y conservan sus dimensiones y el resto de su contenido visual.
12. La navegación, el selector de idioma, los enlaces y el resto de las funcionalidades existentes se mantienen operativos.

## 4. Validación

- Revisar ambas portadas frente a [REQ-001](../../project-definition.md#req-001) y comprobar su equivalencia semántica, las etiquetas de idioma y el enlace entre versiones.
- Revisar los enlaces de navegación y recursos, confirmar que apuntan a destinos existentes y comprobar que las secciones «Próximamente» no enlazan a destinos inexistentes y que el repositorio se presenta como público.
- Recorrer las páginas de contenido de ambos idiomas y comprobar que sus cabeceras usan la composición actualizada, que el nombre accesible es «Sencif» y que no cambian los destinos ni el comportamiento de navegación.
- Comprobar la portada y las cabeceras en escritorio y móvil, incluida la navegación por teclado, el foco visible, el selector de idioma y la ausencia de desplazamiento horizontal involuntario, conforme a la estrategia de validación global.
- Comparar las dos variantes SVG con sus versiones anteriores y verificar que las rutas, colores y degradados del símbolo y sus cinco elementos interiores no han cambiado; confirmar que sencif-icon.svg y favicon.ico permanecen intactos.
- Comparar los mockups actualizados con los originales para confirmar que la cabecera refleja la composición nueva y el estado público del repositorio, y que se conservan las dimensiones, los demás textos y el resto del diseño.

## 5. Restricciones

- Mantener el sitio estático con HTML5 y CSS nativo, sin frameworks de frontend ni dependencias de ejecución adicionales para la web.
- Mantener las páginas HTML independientes para inglés y español, los recursos compartidos en docs/assets/ y el funcionamiento bajo la ruta de proyecto de GitHub Pages.
- Aplicar la nueva composición a todas las cabeceras de páginas de contenido en ambos idiomas y en escritorio y móvil, usando el símbolo gráfico oficial como inicial de «Sencif», seguido por «encif» y el punto azul final.
- Limitar los cambios de marca a sencif-logo.svg y sencif-logo-dark.svg y a sus copias compartidas necesarias para las páginas. No modificar sencif-icon.svg ni favicon.ico; no alterar la forma, colores, degradados o elementos interiores del símbolo.
- Conservar las funcionalidades existentes. No crear páginas vacías para contenidos todavía no implementados ni trasladar a la portada las explicaciones especializadas de otras secciones.
- Mantener visibles como «Próximamente» las secciones cuyos contenidos aún no estén implementados, sin enlazarlas a destinos inexistentes. Presentar el repositorio oficial como público.
- Actualizar los mockups y las referencias documentales de marca afectados. Preservar sin cambios los documentos históricos de la iteración 1.

## 6. Consideraciones éticas

La portada y las cabeceras no requieren registro ni recopilan datos personales. Se aplican las reglas globales de privacidad: no añadir rastreadores, cookies no necesarias ni servicios de terceros que recopilen datos sin una decisión expresa. El nombre accesible completo «Sencif» mantiene identificable la marca para tecnologías de asistencia. No se han identificado otras consideraciones específicas para este alcance.