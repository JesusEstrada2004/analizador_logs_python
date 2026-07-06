# Analizador de Logs en Python

## Descripción del proyecto

Este proyecto corresponde a la actividad individual: **IA como Herramienta, no como Autor: Desarrollo Guiado y Validado de un Script en Python**.

El programa desarrollado permite analizar un archivo de texto que simula registros de eventos de una aplicación. Cada línea puede contener un nivel de severidad, una fecha y un mensaje.

El script identifica:

- Total de eventos analizados.
- Cantidad de eventos INFO.
- Cantidad de eventos WARNING.
- Cantidad de eventos ERROR.
- Líneas con fecha válida.
- Líneas mal formateadas o incompletas.

## Formato esperado de cada línea

El formato esperado es:

[NIVEL] YYYY-MM-DD Mensaje

Ejemplo:

[INFO] 2025-01-10 User logged in

## Niveles válidos

Los niveles permitidos son:

- INFO
- WARNING
- ERROR

## Reglas de validación

Una línea se considera válida si cumple con estas condiciones:

1. Tiene un nivel entre corchetes.
2. El nivel es INFO, WARNING o ERROR.
3. Tiene una fecha en formato YYYY-MM-DD.
4. La fecha es una fecha real.
5. Tiene un mensaje después de la fecha.

Una línea se considera mal formateada si:

- Está vacía.
- No tiene nivel de severidad.
- Tiene un nivel no permitido, por ejemplo DEBUG.
- No tiene fecha.
- Tiene una fecha inválida.
- No tiene mensaje.
- No cumple con la estructura esperada.

## Decisiones técnicas

Se decidió contar todas las líneas dentro del total de eventos, aunque estén mal formateadas, porque todas forman parte del archivo analizado.

También se decidió que si una línea tiene un nivel válido, ese nivel puede contarse en su categoría aunque la línea tenga otro problema, por ejemplo una fecha inválida.

## Archivos del proyecto

- `analizador_logs.py`: script principal.
- `logs_buenos.txt`: archivo de prueba con líneas correctas.
- `logs_con_errores.txt`: archivo de prueba con errores e inconsistencias.
- `reflexion_tecnica.md`: reflexión sobre el uso de IA.
- `evidencia_pruebas.md`: evidencia de pruebas realizadas.

## Cómo ejecutar el programa

Desde la terminal, dentro de la carpeta del proyecto, ejecutar:

python analizador_logs.py

Luego ingresar el nombre del archivo a analizar:

logs_buenos.txt

o:

logs_con_errores.txt