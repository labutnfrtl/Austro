from typing import Optional

from core.lector_sensores import (
    ID_SENSOR_PIR,
    INDICE_PIR,
    leer_trama_con_reintentos,
)
from database.pir import insertar_datos_PIR

acumulador_valores: list[float] = []


def promedio_pir(max_reintentos: int = 3, espera: float = 2) -> bool:
    """
    Lee datos del Arduino y los acumula sin insertar en la base de datos.
    """
    trama = leer_trama_con_reintentos(
        INDICE_PIR + 1,
        max_reintentos=max_reintentos,
        espera=espera,
    )
    if trama is None:
        return False

    try:
        movimiento_value = float(trama[INDICE_PIR])
        acumulador_valores.append(movimiento_value)
        return True
    except Exception as exc:
        print(f"Error al convertir el dato: {exc}")
        return False


def insertar_promedio() -> tuple[Optional[float], int]:
    """
    Calcula el promedio de los datos acumulados y lo inserta en la base de datos.
    Luego reinicia el acumulador.
    """
    cantidad = len(acumulador_valores)
    if cantidad == 0:
        print("No hay datos acumulados para insertar.")
        return None, 0

    promedio_valor = sum(acumulador_valores) / cantidad
    insertar_datos_PIR(ID_SENSOR_PIR, promedio_valor)
    acumulador_valores.clear()

    return promedio_valor, cantidad
