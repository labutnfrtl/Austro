from core.lector_sensores import (
    ID_SENSOR_MQ7,
    INDICE_MQ7,
    leer_trama_con_reintentos,
)
from database.mq7 import insertar_datos_MQ7


def cargar_datos_MQ7(max_reintentos: int = 3, espera: float = 2) -> bool:
    """
    Lee los datos de CO desde el Arduino
    y los almacena en la base de datos con timestamp automático.
    Reintenta si no recibe datos válidos.
    """
    trama = leer_trama_con_reintentos(
        INDICE_MQ7 + 1,
        max_reintentos=max_reintentos,
        espera=espera,
    )
    if trama is None:
        return False

    try:
        co_value = float(trama[INDICE_MQ7])
        insertar_datos_MQ7(ID_SENSOR_MQ7, co_value)
        return True
    except Exception as exc:
        print(f"Error al convertir o insertar datos: {exc}")
        return False