# Validación: Acceso al repositorio y participación de la comunidad

## Resultado

El incremento implementa el botón oficial de GitHub en las cabeceras de las doce páginas públicas. El contador solo se muestra con un recuento válido, reutiliza durante diez minutos la caché de sesión y conserva el enlace cuando la API no está disponible. Los diagramas de las dos tareas se generaron con PlantUML y sus enlaces de código son relativos y válidos.

## Criterios de éxito

| # | Resultado | Comprobación y evidencia |
|---|---|---|
| 1 | Cumplido | Inventario de `docs/`: 12 páginas públicas, cada una con enlaces desktop y móvil a `https://github.com/Sencif/Sencif`. `py -3 tests/seo.py` pasó. |
| 2 | Cumplido | La sesión Playwright local recibió una respuesta pública HTTP 200 de `https://api.github.com/repos/Sencif/Sencif`; el contador mostró el recuento devuelto (1 en esa consulta). La prueba interceptada confirmó validación de `stargazers_count` sin credenciales ni dependencias. |
| 3 | Cumplido | `tests/browser-github-stars.js` comprobó una consulta inicial, reutilización en recarga sin nueva solicitud, renovación de caché vencida y ausencia de sondeo durante la espera de un segundo. El código limita la caché a 600 000 ms y no contiene temporizadores. |
| 4 | Cumplido | La misma prueba suministró JSON inválido y fallo de red, tanto sin caché como con caché vencida: los contadores quedaron ocultos y los enlaces conservaron el destino oficial. |
| 5 | Cumplido | Playwright abrió el menú móvil con teclado a 390 px y confirmó visible allí el enlace con estrellas; la regresión recorrió 390 y 1440 px, sin desbordamientos ni recursos rotos. El indicador CSS de foco visible existente se mantiene. |
| 6 | Cumplido | La prueba comprobó «stars» / «star» en inglés y «estrellas» / «estrella» en español, además de ambas cabeceras desktop/móvil. |
| 7 | Cumplido | `tests/seo.py` pasó con 12 páginas y 14/14 pruebas unitarias SEO pasaron. La regresión de navegador cubrió 96 escenarios bilingües con y sin JavaScript y bajo `/` y `/sencif-web/`. |

## Ejecuciones

- `py -3 tests/seo.py` — correcto: 12 páginas, metadatos, enlaces, idiomas, canónicas y sitemap coherentes.
- `py -3 -m unittest discover -s tests -p "test_*.py" -v` — correcto: 14/14 pruebas. El primer intento no pudo crear copias temporales por las restricciones del sandbox; el mismo comando pasó al ejecutarse con permiso para que la suite crease y eliminase sus temporales.
- `playwright-cli -s=iteration11-stars-final3 run-code --filename tests/browser-github-stars.js` — correcto: respuesta válida, caché reciente, caché vencida, sin sondeo, singular español, teclado en móvil, respuesta inválida, fallo de red y enlace preservado.
- `playwright-cli -s=iteration11-stars-diag2 run-code --filename tests/browser-seo.js` — correcto: 96 escenarios en Chrome 158.0.8127.108, sin errores de la matriz; 12 páginas, ambos idiomas, JavaScript activado/desactivado, anchuras 390/1440 px y bases `/` y `/sencif-web/`.
- `java -jar .../jebbs.plantuml-2.18.1/plantuml.jar -tsvg` — correcto con PlantUML 1.2024.3 y Graphviz 2.44.1. Se generaron los cuatro SVG. Los cuatro archivos son XML con raíz `<svg>`, no contienen mensajes de error y conservan 56 enlaces relativos en total; todos los destinos resuelven desde `artifacts/`.
- El CLI Playwright 0.1.25 también completó la muestra de entorno indicada por la skill: abrió una página local, rellenó «Test text», activó «Check» y mostró «Result: environment-ok».

## Fallos iniciales y límites

Los primeros intentos del test específico se detuvieron por una aserción de visibilidad del enlace móvil cuando el menú estaba cerrado, por interceptores conservados en sesiones reutilizadas y por consultar texto visible dentro del menú móvil cerrado. Se corrigió el test para distinguir el atributo oculto del estado del menú, aislar el caso singular y ejecutar el resultado final en una sesión limpia. El primer intento de la regresión general registró cancelaciones de la solicitud opcional de GitHub durante la navegación; se actualizó el comprobador para ignorar únicamente los abortos de ese endpoint. La prueba específica sigue cubriendo errores reales de esa API y confirmó el fallback.

La muestra de entorno registró un 404 al solicitar un favicon que esa página de prueba no incluye; la interacción requerida de entrada, botón y resultado sí pasó.

La validación se realizó sobre los archivos locales. No se publicó ni actualizó el sitio alojado; la definición global requiere autorización expresa para futuras publicaciones.

## AI Agent Participation

| Agente | Proveedor | Modelo | Actividades | Fecha |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 (variante exacta desconocida) | Análisis de requisitos, mapa y código; planificación; cambios en doce páginas, estilos y script; pruebas de navegador y regresión SEO; generación y revisión de PlantUML/SVG; actualización de tareas, validación y mapa acumulado. | 2026-12-07 |
