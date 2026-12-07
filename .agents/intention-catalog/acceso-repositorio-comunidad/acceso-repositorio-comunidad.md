# Intención: Acceso al repositorio y participación de la comunidad

## 1. Intención

Incorporar en las cabeceras de todas las páginas públicas del sitio, en inglés y español, un botón de GitHub que facilite el acceso al repositorio oficial de Sencif y muestre dinámicamente su número de estrellas. Si el contador no está disponible, el enlace al repositorio deberá seguir funcionando. Esta intención aborda [REQ-012](../../project-definition.md#req-012).

## 2. Contexto del dominio

- El repositorio oficial de Sencif es `https://github.com/Sencif/Sencif`.
- El sitio es estático y público, con páginas HTML independientes en inglés y español. Las páginas comparten identidad visual y navegación.
- Las estrellas son una señal de interés del repositorio en GitHub. El contador debe reflejar el valor disponible en GitHub, sin impedir el acceso al repositorio cuando no pueda obtenerse.
- La cifra se obtendrá directamente de la API pública de GitHub desde el navegador, mediante JavaScript nativo, sin autenticación, credenciales ni dependencias adicionales. La comunicación con la API queda autorizada exclusivamente para obtener el número de estrellas.
- Para minimizar solicitudes, al cargar una página se reutilizará el último valor obtenido durante la sesión del navegador si no han transcurrido más de diez minutos. Si no hay un valor vigente en caché, se hará una consulta inicial a la API; no habrá consultas periódicas.
- Si la API no permite obtener el valor y no hay un valor en caché vigente, se ocultará el contador, sin mostrar errores ni valores ficticios. El botón seguirá enlazando al repositorio.

## 3. Criterios de éxito

1. Todas las páginas públicas del sitio muestran en su cabecera un botón de GitHub que enlaza a `https://github.com/Sencif/Sencif`.
2. El botón muestra el número de estrellas obtenido dinámicamente de la API pública de GitHub, sin autenticación, credenciales ni dependencias adicionales.
3. En cada carga, se reutiliza el último número obtenido durante la sesión del navegador si su antigüedad no supera diez minutos; si no existe un valor vigente en caché, se efectúa una consulta inicial a la API. No se realizan consultas periódicas.
4. Si la API no devuelve el número y no existe un valor en caché vigente, el contador queda oculto, no se muestran mensajes de error ni valores ficticios y el botón sigue enlazando al repositorio.
5. El botón queda integrado con la identidad visual y la navegación existentes, se adapta a escritorio y móvil y puede utilizarse con teclado y tecnologías de asistencia.
6. El botón y su comportamiento están disponibles en las versiones inglesa y española, con etiquetas comprensibles en el idioma correspondiente.

## 4. Validación

- Inventariar las páginas públicas en ambos idiomas y comprobar que cada cabecera incluye el botón con el destino oficial.
- Comprobar el valor mostrado frente a la respuesta de la API pública de GitHub. Con un valor de caché vigente, comprobar que se reutiliza y no se hace una nueva solicitud; sin valor vigente, comprobar que se hace una consulta inicial. Confirmar que no hay sondeo periódico y que un valor de más de diez minutos no se reutiliza.
- Simular o provocar una respuesta de contador no disponible, tanto con caché vigente como sin ella. Confirmar que con caché vigente se mantiene el valor; sin valor vigente el contador se oculta, no aparece error ni cifra ficticia y el enlace al repositorio sigue operativo.
- Revisar presentación en escritorio y móvil, navegación por teclado, foco visible, nombre accesible y etiquetas en ambos idiomas.

## 5. Restricciones

- Respetar la arquitectura estática del sitio y la navegación compartida entre páginas inglesas y españolas.
- Utilizar JavaScript nativo solo si es necesario para la interacción, conforme a la definición global del proyecto.
- No añadir servicios backend ni dependencias de ejecución al sitio.
- Consultar exclusivamente la API pública de GitHub y únicamente para obtener el número de estrellas. No utilizar autenticación, credenciales ni dependencias adicionales. Reutilizar el último valor de la sesión del navegador mientras tenga diez minutos de antigüedad o menos; si no hay valor vigente, realizar una consulta inicial al cargar la página, sin consultas periódicas.

## 6. Consideraciones éticas

La persona responsable autoriza las solicitudes directas desde el navegador a la API pública de GitHub exclusivamente para consultar el número de estrellas del repositorio. La integración no usará credenciales ni autenticación. No se autoriza el uso de esa comunicación para otros fines. El valor almacenado temporalmente en caché es el recuento público de estrellas y se reutiliza solo durante la sesión del navegador, mientras no supere diez minutos.
