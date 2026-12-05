import time

from database.constructor_db import inicializar_db

ESPERA_INICIALIZACION_SEG = 5


def setup() -> None:
    """Inicializa la base de datos y espera a que quede disponible."""
    inicializar_db()
    time.sleep(ESPERA_INICIALIZACION_SEG)