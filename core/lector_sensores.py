import time
from typing import Optional

import hardware.arduino as dato

# Mapeo de sensores de Temperatura/Humedad: (idSensor, indice_temp, indice_hum)
SENSORES_TH = (
    (1, 1, 0),
    (2, 3, 2),
    (3, 5, 4),
)
LONGITUD_MINIMA_TH = 6

ID_SENSOR_MQ7 = 4
INDICE_MQ7 = 6

ID_SENSOR_PIR = 5
INDICE_PIR = 7

ID_SENSOR_LDR = 6
INDICE_LDR = 8


def leer_trama_con_reintentos(
    longitud_minima: int,
    max_reintentos: int = 3,
    espera: float = 2,
) -> Optional[list[str]]:
    """
    Lee una trama de datos desde el Arduino reintentando hasta obtener
    al menos `longitud_minima` elementos válidos.
    """
    for intento in range(max_reintentos):
        trama = dato.leer_datos()
        if trama and len(trama) >= longitud_minima:
            return trama

        print(
            f"Intento {intento + 1}: No se recibieron datos válidos del Arduino. "
            f"Reintentando en {espera} segundos..."
        )
        time.sleep(espera)

    print(
        "No se pudieron obtener datos válidos del Arduino "
        "después de varios intentos."
    )
    return None
