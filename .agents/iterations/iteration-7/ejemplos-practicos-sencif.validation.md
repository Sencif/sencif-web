# Informe de validación: Ejemplos prácticos de Sencif

## Resultado

Revisión del **1 de diciembre de 2026**. Las páginas bilingües, la traza local y el ejemplo ilustrativo están implementados. Los recorridos locales de Edge y las comprobaciones estructurales pasaron para los escenarios descritos. La disponibilidad pública del repositorio y de los registros de Sencif Web no está confirmada: las seis consultas directas a GitHub devolvieron 404. Por esta razón, el criterio 2 de la intención y la tarea T-004 siguen pendientes; no se considera completa la intención.

## Criterios de éxito

1. **Relación entre intención, plan, tareas, validación y código — Cumplido localmente.** La página inglesa y la española muestran la traza de la iteración 1 desde [REQ-001](../../project-definition.md#req-001) hasta UC-001, T-001, páginas de código y validación. Los enlaces a registros externos están agrupados por función y el mapa acumulado está enlazado. La verificación local de rutas y anclas de las doce páginas revisadas no encontró destinos internos inexistentes ni identificadores duplicados.
2. **Traza real con artefactos públicos accesibles — Pendiente; no cumplido.** La consulta a GitHub del repositorio `Sencif/sencif-web` y a sus cinco registros enlazados (intención, plan, tareas, validación y mapa) devolvió 404 en los seis destinos. La página informa que son destinos previstos y que el acceso público no está confirmado. Los enlaces no se declaran accesibles.
3. **Distinción entre registros reales, ejemplos y evidencia — Cumplido.** La traza está rotulada como registro real de la iteración 1 y se contrasta con archivos locales. El aviso aclara que la validación fue local y que no demuestra una publicación. El ejemplo de exportación CSV está rotulado como ilustrativo y no atribuye código ni resultados reales.
4. **Equivalencia bilingüe y navegación — Cumplido en los escenarios probados.** Las páginas declaran `lang`, canonicals y alternates EN/ES recíprocos. Playwright verificó la navegación móvil desde la portada inglesa, el selector entre páginas de ejemplos y la conservación del fragmento `#illustrative`. El contenido y los enlaces internos se revisaron en ambas versiones.
5. **Ejemplo adicional claramente ilustrativo — Cumplido.** El escenario CSV y cada sección están presentados como didácticos, no como registros de Sencif Web.

## Comprobaciones ejecutadas

- Playwright CLI 0.1.25 con Microsoft Edge 158.0.4370.45 y servidor HTTP local con raíz `docs/`.
- Se abrió la página de ejemplos en inglés, se siguió el enlace «Read the illustrative example» y se cambió al español. Se confirmó `lang=en` y luego `lang=es`, la URL española y la conservación de `#illustrative`.
- Playwright recorrió las doce páginas inglesas y españolas a 390 y 1440 px (24 escenarios). En todos coincidieron clientWidth y scrollWidth, se declaró el idioma esperado y se encontró el enlace de ejemplos en la navegación.
- La revisión de consola al final de los recorridos no registró errores ni advertencias.
- Una inspección estructural de doce páginas HTML confirmó enlaces locales existentes, destinos de fragmento, ausencia de IDs duplicados, `lang` declarado y enlace de ejemplos en las navegaciones afectadas.
- Se contrastó el resumen real con la intención, el plan, las tareas, el informe, el mapa y las páginas fuente locales de la iteración 1.
- PlantUML 1.2024.3 con Java 21.0.1 y Graphviz 2.44.1 generó los seis SVG de T-001 a T-003. Los archivos tienen raíz XML `svg`, no contienen mensajes de error y los enlaces de código son relativos y apuntan a archivos existentes.
- La consulta a la API pública de GitHub comprobó el repositorio y los cinco registros; los seis devolvieron 404. Esta comprobación fallida impide confirmar el acceso público.

## Pruebas no ejecutadas y límites

- No se ejecutaron Firefox ni WebKit; solo se comprobó Microsoft Edge basado en Chromium.
- No se hizo una auditoría automatizada completa WCAG 2.2 AA ni una comparación visual con capturas de referencia. Se comprobó el recorrido móvil, el cambio de idioma, el foco por Tab y la ausencia de desplazamiento horizontal en las anchuras indicadas; no equivale a certificar accesibilidad completa.
- No se comprobó la URL pública de GitHub Pages ni se publicó el sitio.
- En las primeras invocaciones de Playwright fallaron expresiones auxiliares por el quoting de PowerShell y un selector CSS de atributo sin comillas. Se corrigieron las invocaciones y los recorridos posteriores completaron sin errores; esos fallos iniciales no se contaron como comprobaciones superadas.
- El criterio 2 y T-004 permanecen pendientes por los 404 de GitHub. No se modificaron permisos.

## AI Agent Participation

| Agent | Provider | Model | Activities | Date |
|---|---|---|---|---|
| Codex | OpenAI | GPT-6 | Revisión de configuración y requisitos, planificación, implementación de páginas bilingües y navegación, verificación local, diagramas, consulta de acceso público y actualización del mapa de código | 2026-12-01 |
