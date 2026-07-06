# Reflexión técnica sobre el uso de IA

## Nombre de la actividad

IA como Herramienta, no como Autor: Desarrollo Guiado y Validado de un Script en Python.

## Objetivo del proyecto

El objetivo del proyecto fue desarrollar un script en Python capaz de analizar un archivo de texto que simula registros de eventos de una aplicación.

El programa permite leer un archivo seleccionado por el usuario, analizar cada línea, identificar el nivel de severidad, validar si existe una fecha correcta y generar un resumen claro en consola.

## Partes del código apoyadas por IA

La Inteligencia Artificial fue utilizada como una herramienta de apoyo durante el desarrollo del proyecto.

La IA ayudó principalmente en:

- Sugerir una estructura inicial de funciones.
- Proponer una expresión regular para identificar el nivel, la fecha y el mensaje.
- Explicar cómo validar fechas usando la librería `datetime`.
- Ayudar a organizar la salida del resumen en consola.
- Sugerir posibles casos de prueba.

Sin embargo, la IA no tomó las decisiones finales sobre las reglas de validación. Estas decisiones fueron revisadas, ajustadas y aprobadas por el estudiante.

## Decisiones tomadas por el estudiante

Como estudiante, decidí que una línea válida debía cumplir con el siguiente formato:

[NIVEL] YYYY-MM-DD Mensaje

También decidí que los únicos niveles aceptados serían:

- INFO
- WARNING
- ERROR

Una línea se considera mal formateada cuando falta información importante, como el nivel, la fecha o el mensaje.

También decidí que todas las líneas del archivo deben contarse dentro del total de eventos analizados, aunque algunas estén incorrectas. Esta decisión se tomó porque el programa analiza el archivo completo y no solamente las líneas válidas.

Otra decisión importante fue permitir que una línea con nivel válido pueda contarse en su categoría aunque tenga otro error, por ejemplo una fecha inválida. Esto permite rescatar información parcial de la línea.

## Ejemplo de sugerencia mejorada de la IA

Una posible sugerencia de IA fue validar la fecha únicamente con una expresión regular como:

\d{4}-\d{2}-\d{2}

Esta validación era incompleta, porque una fecha como:

2025-99-99

cumple con el patrón de la expresión regular, pero no representa una fecha real.

Para corregir esto, se decidió usar la función `datetime.strptime`, que permite validar tanto el formato como la existencia real de la fecha.

Gracias a esta corrección, el programa puede diferenciar entre una fecha con formato correcto y una fecha realmente válida.

## Casos borde considerados

El programa considera los siguientes casos borde:

- Líneas vacías.
- Líneas sin nivel de severidad.
- Niveles no permitidos, como DEBUG.
- Líneas sin fecha.
- Fechas con formato incorrecto.
- Fechas imposibles, como 2025-99-99.
- Líneas sin mensaje.
- Archivo inexistente.

## Casos borde no considerados

No se implementó soporte para horas, minutos, segundos o zonas horarias, porque la actividad únicamente solicita validar una fecha simple.

Tampoco se implementó una interfaz gráfica, porque el requisito indica que los resultados deben mostrarse en consola.

## Aprendizaje obtenido

Esta actividad permitió comprender que la IA puede ser una herramienta útil para apoyar el desarrollo de código, pero no debe reemplazar el criterio técnico del estudiante.

La IA puede ayudar a generar ideas, explicar errores o sugerir estructuras, pero el desarrollador debe validar el código, probarlo y tomar las decisiones finales.

El aprendizaje principal fue que la responsabilidad del código entregado sigue siendo humana. La IA puede acelerar el proceso, pero el estudiante debe entender qué hace cada parte del programa y por qué se tomaron ciertas decisiones.