# Tareas: Portada bilingüe de Sencif

Las tareas siguen el [plan aprobado](portada-bilingue.plan.md). Los estados se marcan al completar la implementación y los artefactos exigidos.

<a id="t-001"></a>
## T-001 — Crear el contenido y la estructura de las dos portadas

**Casos de uso:** [UC-001](portada-bilingue.plan.md#uc-001), [UC-003](portada-bilingue.plan.md#uc-003).

- [x] Crear las páginas HTML inglesa y española con contenido equivalente, metadatos correctos, enlaces de idioma, navegación a contenido disponible, secciones próximas sin destinos ficticios y aviso de acceso restringido al repositorio.
- [x] Documentar los elementos implementados y generar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos**

- [docs/index.html](../../../docs/index.html): documento HTML inglés, secciones y anclas disponibles, metadatos y avisos. Operaciones públicas: ninguna.
- [docs/es/index.html](../../../docs/es/index.html): documento HTML español equivalente. Operaciones públicas: ninguna.

**Diagramas**

- Componentes: [fuente PlantUML](artifacts/T-001-components.puml) · [SVG](artifacts/T-001-components.svg).
- Secuencia: [fuente PlantUML](artifacts/T-001-sequence.puml) · [SVG](artifacts/T-001-sequence.svg).

<a id="t-002"></a>
## T-002 — Implementar identidad visual, navegación y diseño adaptable

**Casos de uso:** [UC-001](portada-bilingue.plan.md#uc-001), [UC-002](portada-bilingue.plan.md#uc-002).

- [x] Crear estilos compartidos y adaptar las dos portadas a escritorio y móvil, integrando únicamente los recursos de marca aprobados que se utilizan.
- [x] Mantener accesibles el menú móvil y el selector de idioma; conservar el fragmento al cambiar de idioma y diferenciar la guía transversal de project-definition.md del retorno de validación en el resumen visual.
- [x] Documentar los elementos implementados y generar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos**

- [docs/assets/site.css](../../../docs/assets/site.css): estilos compartidos, diseño adaptable, conexiones continuas desde la guía transversal, retorno discontinuo mediante `.workflow-loop`, contraste y foco visible, movimiento reducido y colores forzados. Incluye el ajuste de los rótulos del ciclo entre 721 y 940 px. Operaciones públicas: ninguna.
- [docs/assets/language-switcher.js](../../../docs/assets/language-switcher.js): listener interno que conserva el fragmento al activar un enlace de idioma. No exporta operaciones públicas.
- [docs/assets/sencif-logo-dark.svg](../../../docs/assets/sencif-logo-dark.svg): logotipo aprobado para fondo oscuro.
- [docs/assets/favicon.ico](../../../docs/assets/favicon.ico): icono de marca aprobado.
- [docs/index.html](../../../docs/index.html) y [docs/es/index.html](../../../docs/es/index.html): selector de idioma, menú nativo basado en details/summary y elemento decorativo `.workflow-loop`, oculto a las tecnologías de asistencia. Operaciones públicas: ninguna.

**Diagramas**

- Componentes: [fuente PlantUML](artifacts/T-002-components.puml) · [SVG](artifacts/T-002-components.svg).
- Secuencia: [fuente PlantUML](artifacts/T-002-sequence.puml) · [SVG](artifacts/T-002-sequence.svg).

<a id="t-003"></a>
## T-003 — Verificar las dos portadas y sus escenarios de uso

**Casos de uso:** [UC-001](portada-bilingue.plan.md#uc-001), [UC-002](portada-bilingue.plan.md#uc-002), [UC-003](portada-bilingue.plan.md#uc-003).

- [x] Verificar contenido y equivalencia lingüística, metadatos, enlaces, navegación por teclado, cambio de idioma, recursos, diseño adaptable en once anchuras, ausencia de desbordamiento horizontal y de rótulos fuera de las fases, y resumen visual conforme a los criterios del plan. Comprobar ambos idiomas sin JavaScript y el acceso desde la raíz HTTP y bajo un prefijo.
- [x] Registrar los resultados y generar los diagramas de componentes y secuencia en PlantUML y SVG.

**Componentes y elementos**

- [docs/index.html](../../../docs/index.html) y [docs/es/index.html](../../../docs/es/index.html): contenido, metadatos, destinos y navegación verificados. Operaciones públicas: ninguna.
- [docs/assets/site.css](../../../docs/assets/site.css): presentación adaptable verificada. Operaciones públicas: ninguna.
- [docs/assets/language-switcher.js](../../../docs/assets/language-switcher.js): cambio de idioma y conservación del fragmento verificados. No exporta operaciones públicas.
- [docs/assets/sencif-logo-dark.svg](../../../docs/assets/sencif-logo-dark.svg) y [docs/assets/favicon.ico](../../../docs/assets/favicon.ico): respuestas HTTP y carga del logotipo comprobadas.

**Informe y evidencias**

- [Informe de validación](portada-bilingue.validation.md).
- [Resultados de navegador de la revisión del 29 de noviembre de 2026](artifacts/browser-validation.json).
- [Captura de escritorio en inglés](artifacts/landing-desktop.png) · [captura móvil en inglés](artifacts/landing-mobile.png).
- [Captura de escritorio en español](artifacts/landing-desktop-es.png) · [captura móvil en español](artifacts/landing-mobile-es.png).

**Diagramas**

- Componentes: [fuente PlantUML](artifacts/T-003-components.puml) · [SVG](artifacts/T-003-components.svg).
- Secuencia: [fuente PlantUML](artifacts/T-003-sequence.puml) · [SVG](artifacts/T-003-sequence.svg).
