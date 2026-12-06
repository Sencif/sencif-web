# Validación: Portada bilingüe de Sencif

## Resultado

Los tres trabajos de la iteración se completaron. Se cambió únicamente la composición tipográfica del nombre en los dos SVG oficiales y su copia oscura compartida: la S gráfica existente queda como inicial, seguida de «encif» y el punto azul. Se conservaron las doce páginas, sus controles y el nombre accesible completo «Sencif».

## Criterios de éxito

| # | Resultado | Comprobación y evidencia |
|---|---|---|
| 1 | Cumplido | [seo.py](../../../tests/seo.py) y [browser-seo.js](../../../tests/browser-seo.js): rutas inglesas/españolas, atributo `lang`, canonicals, alternates, navegación entre versiones y metadatos. |
| 2 | Cumplido | Revisión de ambas portadas frente a la intención y REQ-001; el cambio no altera su contenido. La regresión confirmó un `h1` y contenido principal presente en cada página. |
| 3 | Cumplido | [browser-seo.js](../../../tests/browser-seo.js): selector en ambos sentidos, menú móvil activado con teclado y vistas de 390 y 1440 píxeles, con JavaScript activado y desactivado. |
| 4 | Cumplido | Capturas y vistas en navegador a escritorio y móvil; las 96 visitas no detectaron desbordamiento horizontal ni imágenes rotas. Las dimensiones de los mockups se preservaron. Una pulsación Tab en móvil llevó al enlace «Skip to content» con `:focus-visible` y contorno sólido de 3 px. |
| 5 | Cumplido | Las portadas mantienen `project-definition.md` bajo «Project-wide guidance» / «Directrices globales del proyecto» como referencia para todas las intenciones e iteraciones, fuera de las cuatro etapas del ciclo. |
| 6 | Cumplido | `seo.py` comprobó enlaces, recursos, fragmentos y alcanzabilidad de las doce páginas; no señaló destinos locales inexistentes. Las secciones pendientes conservan su estado informativo. |
| 7 | Cumplido | Las dos portadas muestran el enlace oficial como «Public» / «Público» y el estado público. La inspección de navegador confirmó los textos accesibles y no halló mensajes de acceso restringido. |
| 8 | Cumplido | Las doce imágenes de cabecera cargaron el SVG oscuro actualizado; la revisión confirmó S gráfica + «encif» + punto azul, sin S tipográfica redundante. |
| 9 | Cumplido | Los doce `alt` y las etiquetas accesibles SVG dicen «Sencif». La ruta del logo fue inspeccionada en ambos idiomas. |
| 10 | Cumplido | Comparación de las dos variantes con `git HEAD`: las nueve rutas del símbolo y los degradados coinciden; solo cambia el wordmark y la posición del punto. `sencif-icon.svg` y ambos favicons conservaron sus hashes originales. |
| 11 | Cumplido | PNG final: escritorio 1440 × 2397 y móvil 780 × 6564. Comparación de píxeles: cero cambios fuera de las zonas enmascaradas del logo y el estado público; en escritorio también se actualizó la insignia PRIVATE a PUBLIC. |
| 12 | Cumplido | La suite de navegador cubrió navegación bilingüe, selector, menú móvil con teclado, recursos y diseño adaptable; las 14 regresiones de SEO también pasaron. |

## Ejecuciones

- `py -3 tests/seo.py` — correcto: 12 páginas; metadatos, enlaces, idiomas, canonicals y sitemap coherentes.
- `py -3 -m unittest discover -s tests -p "test_*.py" -v` — correcto: 14/14 pruebas.
- `playwright-cli -s=iteration10 run-code --filename tests/browser-seo.js` — correcto: 96 escenarios en Edge 158.0.4370.45, sin errores de consola, respuestas locales fallidas ni solicitudes fallidas. La matriz cubrió las rutas `/` y `/sencif-web/`, JavaScript activado/desactivado y anchos de 390/1440 px.
- Inspección adicional de las doce cabeceras — correcto: nombre accesible, SVG esperado, estado público y vista móvil/escritorio.
- Foco visible — correcto: en viewport de 390 px, Tab enfoca «Skip to content» con `:focus-visible`, contorno `solid 3px rgb(0, 103, 204)`.
- Comparación visual de mockups — correcto: dimensiones conservadas y ningún píxel distinto fuera de las zonas editadas.
- PlantUML 1.2024.3 — los seis SVG se generaron desde sus fuentes `.puml`; XML válido, sin mensajes de error, con enlaces de código relativos que resuelven.

## Límites y pendientes

No se ejecutó una comprobación contra el sitio desplegado: la validación cubre los archivos locales de esta iteración y no incluye publicación. No quedan pruebas fallidas ni tareas de la iteración sin completar.

El plan aprobado contiene una frase antigua que dice `approved-plan=false`, mientras que [current.conf](../current.conf) establece `approved-plan=true`. Se preservó el plan aprobado y no se cambió su alcance; la diferencia es únicamente texto de estado documental.

## Participación de agentes de IA

| Agente | Proveedor | Modelo | Actividades | Fecha |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 (variante exacta desconocida) | Revisión del plan aprobado; actualización de SVG, guía y mockups; diagramas; ejecución de validaciones y actualización del mapa de código. | 2026-12-06 |