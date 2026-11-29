# Plan de trabajo: Portada bilingüe de Sencif

> **Estado:** primer plan pendiente de revisión. La configuración actual indica `first-work-plan=true` y `approved-plan=false`; ese valor lo controla la persona responsable y no se modifica aquí.

## Referencias y alcance

- Intención: [Portada bilingüe de Sencif](../../intention-catalog/portada-bilingue/portada-bilingue.md).
- Definición global: [REQ-001](../../project-definition.md#req-001), [REQ-007](../../project-definition.md#req-007) y [REQ-008](../../project-definition.md#req-008).
- Referencias visuales aprobadas: [mockup de escritorio](../../resources/landing-desktop.png), [mockup móvil](../../resources/landing-mobile.png) y [guía de marca](../../resources/brand/brand.md).

Este incremento creará una portada estática en inglés en `docs/index.html` y otra en español en `docs/es/index.html`, con recursos compartidos en `docs/assets/`. Cubre parcialmente REQ-001, REQ-007 y REQ-008. No desarrollará páginas especializadas ni explicaciones detalladas de instalación, estructura, funcionamiento, skills o ejemplos: sus secciones se identificarán como próximas y no apuntarán a destinos inexistentes. El repositorio oficial tendrá un enlace real acompañado de un aviso claro de acceso restringido mientras siga siendo privado. No se anunciarán descargas no publicadas.

La portada mantendrá la composición y jerarquía de los mockups. El resumen visual mostrará `project-definition.md` como guía transversal de todas las fases, no como una fase adicional. En móvil, sus conexiones se dibujarán separadas del retorno entre validación e intención, para no confundir ambas relaciones. Los enlaces y recursos usarán rutas relativas compatibles con la raíz local y el prefijo de GitHub Pages.

## Reutilización y punto de partida

No hay iteraciones anteriores: `iteration-1` es la iteración actual. El mapa acumulado no existía y se inicializa vacío según las instrucciones del proyecto. Tampoco existe aún la carpeta `docs/`, por lo que no hay componentes ni código de interfaz que reutilizar. Se reutilizarán únicamente los recursos de marca aprobados que necesite la implementación, sin redibujarlos ni generar variantes. La solución seguirá siendo HTML semántico y CSS nativo, sin framework ni dependencias de ejecución.

## Casos de uso

<a id="uc-001"></a>
### UC-001 — Consultar qué es Sencif

**Actor:** persona visitante.

La persona abre la portada en inglés o español y comprende qué es Sencif, a quién se dirige, qué problema aborda y sus principios de sencillez, intención, dirección humana, trabajo iterativo, validación y trazabilidad. El resumen del ciclo, si se presenta, mantiene la definición del proyecto como orientación transversal.

**Requisitos:** [REQ-001](../../project-definition.md#req-001), [REQ-007](../../project-definition.md#req-007).

<a id="uc-002"></a>
### UC-002 — Cambiar de idioma y recorrer la portada

**Actor:** persona visitante.

Desde escritorio o móvil, la persona identifica el idioma activo y puede abrir la portada equivalente en el otro idioma. La navegación principal permite llegar a los contenidos disponibles y comunica qué secciones siguen pendientes.

**Requisitos:** [REQ-007](../../project-definition.md#req-007), [REQ-008](../../project-definition.md#req-008).

<a id="uc-003"></a>
### UC-003 — Identificar recursos y contenidos disponibles

**Actor:** persona visitante.

La persona distingue los destinos disponibles de los contenidos anunciados como próximos y reconoce que el acceso al repositorio oficial está restringido mientras sea privado. Ningún enlace de la portada conduce a una página o descarga inexistente.

**Requisitos:** [REQ-001](../../project-definition.md#req-001), [REQ-008](../../project-definition.md#req-008).

## Tareas propuestas

### T-001 — Crear el contenido y la estructura de las dos portadas

**Casos de uso:** [UC-001](#uc-001), [UC-003](#uc-003).

Crear los documentos HTML independientes en las rutas inglesa y española, con contenido equivalente, `lang` correcto, títulos, descripciones y enlaces alternativos de idioma. Incluir la presentación de Sencif, su público y principios; ofrecer acceso a secciones existentes de la propia portada; identificar como próximas las secciones especializadas; y enlazar el repositorio con el aviso de acceso restringido. No activar enlaces a destinos todavía inexistentes.

### T-002 — Implementar identidad visual, navegación y diseño adaptable

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002).

Crear la hoja de estilos compartida en `docs/assets/`, integrar solo los recursos de marca aprobados que se utilicen y adaptar la composición a escritorio y móvil. Mantener visible el idioma activo y un cambio de idioma accesible; hacer navegable el menú móvil por teclado y con foco visible, usando HTML y CSS cuando basten. Representar el ciclo de forma comprensible en ambos tamaños, con `project-definition.md` transversal y el retorno de validación claramente diferenciado. Ajustar la composición a las longitudes de ambos idiomas.

### T-003 — Verificar las dos portadas y sus escenarios de uso

**Casos de uso:** [UC-001](#uc-001), [UC-002](#uc-002), [UC-003](#uc-003).

Comprobar estructura, contenido equivalente, metadatos de idioma, navegación, cambio entre portadas, destinos y carga de recursos en ambas rutas. Revisar la navegación por teclado, el foco visible, el acceso al contenido sin JavaScript y el desbordamiento horizontal. Comparar las vistas de escritorio y móvil con los mockups aprobados y revisar la representación del ciclo. Usar Playwright CLI o una invocación local compatible después de verificar el entorno con la skill `environment`; obtener capturas o snapshots de ambos tamaños cuando la herramienta esté disponible. Comprobar los navegadores disponibles y dejar constancia de los que no puedan ejecutarse. No hay funcionalidades previas en `docs/` para pruebas de regresión.

## Criterios de éxito y comprobaciones previstas

1. Existen `docs/index.html` y `docs/es/index.html`, con idioma declarado correctamente y contenido equivalente. Se inspeccionarán ambos documentos y se recorrerán sus enlaces de idioma.
2. Ambas portadas explican qué es Sencif, a quién se dirige y sus principios conforme a REQ-001. Se contrastará el contenido con la intención y la definición global.
3. El idioma activo se identifica y se puede cambiar desde escritorio y móvil. Se comprobará el acceso por teclado y que cada control lleva a la portada equivalente.
4. La presentación se adapta a los tamaños de escritorio y móvil de referencia, mantiene accesible el contenido esencial y no causa desplazamiento horizontal involuntario. Se revisarán capturas y medidas del navegador.
5. Si aparece el resumen visual, `project-definition.md` guía transversalmente el ciclo y no se presenta como fase. Se revisarán la estructura y las conexiones en ambas composiciones.
6. Las secciones aún no implementadas están identificadas como próximas y no enlazan a destinos inexistentes. Se comprobarán todos los enlaces internos y externos de navegación.
7. El enlace al repositorio oficial informa claramente de que el acceso está restringido mientras el repositorio continúe privado. Se contrastará el texto con el estado descrito por la definición global.

