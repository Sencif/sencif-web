# Intención: Portada bilingüe de Sencif

## 1. Intención

Ofrecer a las personas visitantes una primera portada pública, clara y bilingüe de Sencif que explique qué es el framework, a quién se dirige y cuáles son sus principios principales. La portada será un punto de entrada al sitio y a los recursos oficiales disponibles. Esta intención cubre parcialmente REQ-001, REQ-007 y REQ-008; la explicación detallada del funcionamiento, la estructura documental, las skills, los ejemplos y la instalación queda fuera de este incremento. Las secciones previstas para esos contenidos permanecerán visibles como «Próximamente», y el enlace al repositorio indicará que el acceso está restringido mientras siga siendo privado.

## 2. Contexto del dominio

- Sencif es un framework ligero de desarrollo de software dirigido por intenciones, con agentes de IA, trabajo incremental y trazabilidad documental. El público principal son desarrolladores y equipos de ingeniería.
- El sitio es público y estático. La persona visitante no necesita autenticarse.
- La portada inglesa se sirve desde `docs/index.html` y la española desde `docs/es/index.html`. Ambas versiones deben ofrecer contenido equivalente y permitir cambiar de idioma.
- El [repositorio oficial de Sencif](https://github.com/Sencif/Sencif) es privado según la definición global del proyecto; mostrar su enlace no debe dar a entender que está disponible públicamente.
- Las referencias visuales aprobadas son el [mockup de escritorio](../../resources/landing-desktop.png), el [mockup móvil](../../resources/landing-mobile.png) y la [guía de marca](../../resources/brand/brand.md). La portada puede resumir el ciclo de Sencif, pero no sustituye la explicación detallada de REQ-002.
- La definición global del proyecto y los requisitos relacionados se encuentran en [project-definition.md](../../project-definition.md), en particular REQ-001, REQ-007 y REQ-008.

## 3. Criterios de éxito

1. Existe una portada inglesa y otra española en las rutas previstas, con idioma declarado correctamente y contenido equivalente en significado.
2. La portada explica qué es Sencif, a quién se dirige y presenta sus principios fundamentales de acuerdo con REQ-001.
3. La persona visitante puede identificar el idioma activo y cambiar a la portada equivalente en el otro idioma desde escritorio y móvil.
4. La composición y navegación se adaptan a escritorio y móvil siguiendo las referencias visuales aprobadas, sin perder acceso al contenido esencial ni causar desplazamiento horizontal involuntario.
5. Los elementos del resumen visual del ciclo, si se incluyen, representan `project-definition.md` como referencia transversal y no como una fase del ciclo.
6. Las secciones previstas para contenidos aún no implementados permanecen visibles e identificadas como «Próximamente», sin enlazar a destinos inexistentes.
7. La portada muestra el enlace al repositorio oficial y comunica claramente que el acceso está restringido mientras el repositorio siga siendo privado.

## 4. Validación

- Revisar el contenido de ambas versiones frente a REQ-001 y comprobar su equivalencia semántica, sus etiquetas de idioma y el enlace entre portadas.
- Revisar los enlaces de navegación y recursos para confirmar que apuntan a destinos existentes; comprobar que las secciones todavía no implementadas muestran «Próximamente» sin enlaces y que el enlace al repositorio informa de la restricción de acceso.
- Comprobar la portada en escritorio y móvil, incluida la navegación por teclado, el foco visible y el selector de idioma. Usar Playwright CLI o una invocación local compatible tras verificar el entorno, conforme a la definición global.
- Comparar la composición con los mockups aprobados y revisar accesibilidad y ausencia de desplazamiento horizontal involuntario en los tamaños de pantalla comprobados.

## 5. Restricciones

- Mantener el sitio estático con HTML5 y CSS nativo, sin frameworks de frontend ni dependencias de ejecución adicionales para la web.
- Mantener documentos HTML independientes para inglés y español, recursos compartidos en `docs/assets/` y funcionamiento bajo la ruta de proyecto de GitHub Pages.
- Limitar este incremento a la portada bilingüe y sus recursos compartidos necesarios. No crear páginas vacías para contenidos todavía no implementados ni trasladar a esta portada las explicaciones especializadas de otras secciones.
- Utilizar las referencias y recursos de marca aprobados sin redibujarlos ni generar variantes por iniciativa propia.
- Mantener visibles como «Próximamente» las secciones cuyos contenidos aún no estén implementados, sin enlazarlas a destinos inexistentes.
- Mientras el repositorio oficial siga siendo privado, mostrar su enlace acompañado de un aviso claro de acceso restringido; no presentarlo como un recurso públicamente disponible.

## 6. Consideraciones éticas

La portada no requiere registro ni necesita recopilar datos personales. Se aplican las reglas globales de privacidad: no añadir rastreadores, cookies no necesarias ni servicios de terceros que recopilen datos sin una decisión expresa. No se han identificado otras consideraciones específicas para este incremento.
