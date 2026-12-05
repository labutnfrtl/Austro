from core.lector_sensores import (
    ID_SENSOR_LDR,
    INDICE_LDR,
    leer_trama_con_reintentos,
)
from database.ldr import insertar_datos_LDR


def cargar_datos_LDR(max_reintentos: int = 3, espera: float = 2) -> bool:
    """
    Lee los datos de luz desde el Arduino
    y los almacena en la base de datos con timestamp automático.
    Reintenta si no recibe datos válidos.
    """
    trama = leer_trama_con_reintentos(
        INDICE_LDR + 1,
        max_reintentos=max_reintentos,
        espera=espera,
    )
    if trama is None:
        return False

    try:
        ldr_value = float(trama[INDICE_LDR])
        insertar_datos_LDR(ID_SENSOR_LDR, ldr_value)
        return True
    except Exception as exc:
        print(f"Error al convertir o insertar datos: {exc}")
        return False