import re
from datetime import datetime
from pathlib import Path


# Niveles de severidad permitidos según las reglas de la actividad.
NIVELES_VALIDOS = ["INFO", "WARNING", "ERROR"]


def validar_fecha(fecha_texto):
    """
    Valida que una fecha tenga formato YYYY-MM-DD
    y que además sea una fecha real.
    """
    try:
        datetime.strptime(fecha_texto, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def analizar_linea(linea):
    """
    Analiza una línea del archivo de logs.

    Formato esperado:
    [NIVEL] YYYY-MM-DD Mensaje
    """

    linea = linea.strip()

    resultado = {
        "nivel": None,
        "fecha_valida": False,
        "mal_formateada": False,
        "motivo": ""
    }

    # Caso 1: línea vacía
    if not linea:
        resultado["mal_formateada"] = True
        resultado["motivo"] = "Línea vacía"
        return resultado

    # Expresión regular para extraer nivel, fecha y mensaje.
    patron = r"^\[(\w+)\]\s*(\d{4}-\d{2}-\d{2})?\s*(.*)$"

    coincidencia = re.match(patron, linea)

    if not coincidencia:
        resultado["mal_formateada"] = True
        resultado["motivo"] = "No cumple con la estructura esperada"
        return resultado

    nivel = coincidencia.group(1)
    fecha = coincidencia.group(2)
    mensaje = coincidencia.group(3).strip()

    # Validar nivel
    if nivel not in NIVELES_VALIDOS:
        resultado["mal_formateada"] = True
        resultado["motivo"] = "Nivel de severidad inválido"
        return resultado

    resultado["nivel"] = nivel

    # Validar que tenga fecha
    if not fecha:
        resultado["mal_formateada"] = True
        resultado["motivo"] = "No tiene fecha"
        return resultado

    # Validar que la fecha sea real
    if not validar_fecha(fecha):
        resultado["mal_formateada"] = True
        resultado["motivo"] = "Fecha inválida"
        return resultado

    resultado["fecha_valida"] = True

    # Validar que tenga mensaje
    if not mensaje:
        resultado["mal_formateada"] = True
        resultado["motivo"] = "No tiene mensaje"
        return resultado

    return resultado


def analizar_archivo(ruta_archivo):
    """
    Lee el archivo de logs y genera un resumen.
    """

    resumen = {
        "total_eventos": 0,
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0,
        "lineas_con_fecha_valida": 0,
        "lineas_mal_formateadas": 0,
        "detalles_errores": []
    }

    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        lineas = archivo.readlines()

    for numero_linea, linea in enumerate(lineas, start=1):
        resumen["total_eventos"] += 1

        resultado = analizar_linea(linea)

        nivel = resultado["nivel"]

        if nivel in NIVELES_VALIDOS:
            resumen[nivel] += 1

        if resultado["fecha_valida"]:
            resumen["lineas_con_fecha_valida"] += 1

        if resultado["mal_formateada"]:
            resumen["lineas_mal_formateadas"] += 1
            resumen["detalles_errores"].append({
                "linea": numero_linea,
                "contenido": linea.strip(),
                "motivo": resultado["motivo"]
            })

    return resumen


def mostrar_resumen(resumen):
    """
    Muestra el resumen del análisis en consola.
    """

    print("\n========== RESUMEN DEL ANÁLISIS ==========")
    print(f"Total de eventos analizados: {resumen['total_eventos']}")
    print(f"Eventos INFO: {resumen['INFO']}")
    print(f"Eventos WARNING: {resumen['WARNING']}")
    print(f"Eventos ERROR: {resumen['ERROR']}")
    print(f"Líneas con fecha válida: {resumen['lineas_con_fecha_valida']}")
    print(f"Líneas mal formateadas o incompletas: {resumen['lineas_mal_formateadas']}")

    if resumen["detalles_errores"]:
        print("\nDetalle de líneas con problemas:")

        for error in resumen["detalles_errores"]:
            print(
                f"Línea {error['linea']}: {error['motivo']} "
                f"--> '{error['contenido']}'"
            )

    print("==========================================\n")


def seleccionar_archivo():
    """
    Solicita al usuario el nombre o ruta del archivo a analizar.
    """

    ruta = input("Ingrese la ruta o nombre del archivo de logs: ").strip()

    archivo = Path(ruta)

    if not archivo.exists():
        print("Error: El archivo no existe.")
        return None

    if not archivo.is_file():
        print("Error: La ruta ingresada no corresponde a un archivo.")
        return None

    return archivo


def main():
    """
    Función principal del programa.
    """

    print("Analizador de archivos de logs")
    print("--------------------------------")

    archivo = seleccionar_archivo()

    if archivo is None:
        return

    resumen = analizar_archivo(archivo)
    mostrar_resumen(resumen)


if __name__ == "__main__":
    main()