from core.lector_sensores import (
    LONGITUD_MINIMA_TH,
    SENSORES_TH,
    leer_trama_con_reintentos,
)
from database.temperaturahumedad import insertar_datos_TH


def cargar_datos_TH(max_reintentos: int = 3, espera: float = 2) -> bool:
    """
    Lee los datos de temperatura y humedad desde el Arduino
    y los almacena en la base de datos con timestamp automático.
    Reintenta si no recibe datos válidos.
    """
    trama = leer_trama_con_reintentos(
        LONGITUD_MINIMA_TH,
        max_reintentos=max_reintentos,
        espera=espera,
    )
    if trama is None:
        return False

    try:
        lecturas = [
            (id_sensor, float(trama[idx_temp]), float(trama[idx_hum]))
            for id_sensor, idx_temp, idx_hum in SENSORES_TH
        ]
        for id_sensor, temperatura, humedad in lecturas:
            insertar_datos_TH(id_sensor, temperatura, humedad)
        return True
    except Exception as exc:
        print(f"Error al convertir o insertar datos: {exc}")
        return False
