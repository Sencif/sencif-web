# Comprobación SEO

Desde la raíz del repositorio, con Python 3 (en Windows puede usarse `py -3`):

```sh
python3 tests/seo.py
python3 -m unittest discover -s tests -p "test_*.py" -v
```

El comprobador descubre todos los HTML bajo `docs/`, exige metadatos propios, un H1 descriptivo, jerarquía de encabezados, identificadores únicos, destinos y fragmentos válidos, recursos existentes y acceso por enlaces HTML desde la portada. Verifica `lang`, canónicas propias, alternas recíprocas `en`/`es`/`x-default`, ausencia de restricciones HTML de indexación y coincidencia exacta del sitemap con las páginas públicas. Detecta también los patrones de caracteres deteriorados encontrados en esta revisión.

Los archivos de verificación de Google en la raíz (`google` + identificador hexadecimal en minúsculas + `.html`) se validan por su contenido exacto `google-site-verification: <nombre del archivo>`, permitiendo únicamente saltos de línea finales. Se conservan sin cambios y se excluyen del inventario de páginas y del sitemap. Un contenido incorrecto impide validar o regenerar el sitemap; otros nombres y archivos en subdirectorios mantienen todas las comprobaciones de contenido. Esta clasificación no confirma una propiedad en Search Console. El comprobador HTTPS sigue descargando y comparando también estos archivos. Google indica [conservar el nombre y contenido de su archivo](https://support.google.com/webmasters/answer/9008080?hl=en).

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

Estas comprobaciones de navegador son locales. La web ya publicada se valida por HTTPS y sin credenciales con:

```sh
python3 tests/public_seo.py --output .agents/iterations/iteration-8/artifacts/public-validation.json
```

El script descarga los doce HTML, el sitemap y los cuatro recursos de `docs/` a una copia temporal. Comprueba HTTP 200, URL final, `Content-Type`, coincidencia con el incremento local (normalizando únicamente CRLF en texto) y ejecuta `check_site()` sobre lo descargado. Conserva cabeceras, redirecciones y huellas SHA-256 en JSON; cualquier cabecera `X-Robots-Tag` o `Link` requiere revisión explícita y produce salida de error. No publica ni modifica el alojamiento.

La ruta normativa de robots es `https://sencif.github.io/robots.txt`, en la raíz del origen; un archivo en `/sencif-web/robots.txt` no controla el rastreo de este alojamiento. Se consulta con un agente genérico y con las cadenas `Googlebot` y `Bingbot`; esto comprueba las respuestas a esas cabeceras, sin emular rastreadores reales. El 404 observado indica que no se suministran reglas, conforme al [RFC 9309, sección 2.3.1.3](https://www.rfc-editor.org/rfc/rfc9309.html#section-2.3.1.3) y al [tratamiento de errores de Google](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec#handling-of-errors-and-http-status-codes). Si robots pasa a responder con otro estado, el script exige revisar su política y no declara el resultado superado automáticamente. La disponibilidad del sitemap puede comunicarse a las herramientas de Google y Bing; esta iteración no accede a cuentas ni envía solicitudes de indexación.

La equivalencia semántica y la exactitud editorial requieren revisión humana o del agente. Los comprobadores no certifican WCAG, indexación efectiva ni posiciones en resultados. La validación de la iteración 8 diferencia la evidencia local de las respuestas públicas observadas en ese momento.
