# Evidencia de pruebas

## Prueba 1: Archivo bien formado

### Archivo utilizado

logs_buenos.txt

### Descripción

Este archivo contiene cinco líneas correctamente formadas. Cada línea tiene:

- Nivel de severidad válido.
- Fecha válida.
- Mensaje del evento.

### Resultado esperado

- Total de eventos analizados: 5
- Eventos INFO: 2
- Eventos WARNING: 1
- Eventos ERROR: 2
- Líneas con fecha válida: 5
- Líneas mal formateadas o incompletas: 0

### Resultado obtenido

El programa mostró correctamente el resumen esperado. No se detectaron líneas mal formateadas.

---

## Prueba 2: Archivo con errores

### Archivo utilizado

logs_con_errores.txt

### Descripción

Este archivo contiene líneas válidas y líneas con errores intencionales, incluyendo:

- Fecha inválida.
- Falta de fecha.
- Nivel no permitido.
- Falta de mensaje.
- Línea sin estructura válida.

### Resultado esperado

- Total de eventos analizados: 7
- Eventos INFO: 2
- Eventos WARNING: 1
- Eventos ERROR: 2
- Líneas con fecha válida: 2
- Líneas mal formateadas o incompletas: 5

### Resultado obtenido

El programa identificó correctamente las líneas con problemas y mostró el motivo de cada error en consola.

Los errores detectados fueron:

- Fecha inválida.
- Falta de fecha.
- Nivel de severidad inválido.
- Falta de mensaje.
- Estructura no válida.

---

## Conclusión de las pruebas

Las pruebas realizadas demuestran que el programa cumple con los requisitos principales de la actividad.

El script puede analizar archivos de logs, clasificar eventos por severidad, validar fechas y detectar líneas incompletas o mal formateadas.