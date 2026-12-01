# Comprobación SEO

Desde la raíz del repositorio, con Python 3 (en Windows puede usarse `py -3`):

```sh
python3 tests/seo.py
python3 -m unittest discover -s tests -p "test_*.py" -v
```

El comprobador descubre todos los HTML bajo `docs/`, exige metadatos propios, un H1 descriptivo, jerarquía de encabezados, identificadores únicos, destinos y fragmentos válidos, recursos existentes y acceso por enlaces HTML desde la portada. Verifica `lang`, canónicas propias, alternas recíprocas `en`/`es`/`x-default`, ausencia de restricciones HTML de indexación y coincidencia exacta del sitemap con las páginas públicas. Detecta también los patrones de caracteres deteriorados encontrados en esta revisión.

Después de añadir, retirar o mover páginas, actualizar los enlaces, las canónicas y las alternas y ejecutar:

```sh
python3 tests/seo.py --write-sitemap
python3 tests/seo.py
```

La generación valida primero los documentos; si hay errores conserva el sitemap existente. No forma parte de la publicación ni exige compilar la web. El archivo XML generado se versiona junto a los HTML. No se inventan fechas `lastmod`, prioridades ni frecuencias de cambio.

La base pública confirmada es `https://sencif.github.io/sencif-web/` y el sitemap preparado es `https://sencif.github.io/sencif-web/sitemap.xml`. Ante un cambio autorizado de dominio o prefijo, actualizar todas las canónicas y alternas, la constante `BASE_URL` del comprobador y regenerar el XML. `--base-url` permite validar una nueva base explícita; no modifica el HTML.

Las pruebas de detección alteran copias temporales: comprueban fragmentos y recursos rotos, idioma y metadatos incorrectos, canónicas, alternas, `noindex`, sitemap desactualizado/duplicado/malformado, páginas añadidas y retiradas, y generación segura.

## Navegador y alojamiento

En una terminal, iniciar la vista local de `docs/` tanto en `/` como en `/sencif-web/`, en el puerto `8768`. El servidor se limita a loopback y se cierra con Ctrl+C:

```sh
python3 tests/preview.py
```

En otra terminal, ejecutar `browser-seo.js` mediante la invocación local compatible de Playwright CLI:

```sh
playwright-cli -s=seo-check open http://127.0.0.1:8768/ --browser msedge
playwright-cli -s=seo-check run-code --filename tests/browser-seo.js
playwright-cli -s=seo-check close
```

La regresión recorre las páginas desde la portada, cambia de idioma y abre el menú por teclado, con y sin JavaScript y a 390/1440 px, bajo ambas bases. Se puede usar otro motor instalado; los resultados solo acreditan el motor ejecutado. La prueba requiere una sesión dedicada sin datos del usuario.

Estas comprobaciones son locales. Tras publicar con autorización, comprobar por HTTPS y sin credenciales las doce canónicas, el sitemap y sus recursos; inspeccionar redirecciones, `Content-Type`, cabeceras `X-Robots-Tag` y `Link`, metadatos servidos y las reglas de robots para Googlebot y Bingbot. La ruta normativa de robots es `https://sencif.github.io/robots.txt`, en la raíz del origen; un archivo en `/sencif-web/robots.txt` no controla el rastreo de este alojamiento. La disponibilidad del sitemap puede comunicarse a las herramientas de Google y Bing después de la publicación; esta iteración no accede a cuentas ni envía solicitudes de indexación.

La equivalencia semántica y la exactitud editorial requieren revisión humana o del agente. El comprobador no certifica WCAG, indexación efectiva, posiciones en resultados ni configuración del alojamiento. Las comprobaciones públicas pendientes se registran en la validación de la iteración 8.
