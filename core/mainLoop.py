from datetime import datetime
import time

import core.carga_ldr as ldr
import core.carga_pir as pir
import core.carga_th as th
import core.cargar_mq7 as mq7

MINUTOS_REGISTRO = (0, 15, 30, 45)
ESPERA_POST_REGISTRO_SEG = 60
ESPERA_LECTURA_PIR_SEG = 1
ESPERA_ERROR_SEG = 5


def _registrar_lecturas() -> bool:
    """Ejecuta la carga de todos los sensores configurados."""
    return bool(
        th.cargar_datos_TH()
        and mq7.cargar_datos_MQ7()
        and pir.insertar_promedio()
        and ldr.cargar_datos_LDR()
    )


def mainLoop() -> None:
    """Bucle principal de muestreo continuo de PIR y registro cada 15 minutos."""
    count = 0
    print("Iniciando toma de datos cada 15 minutos... ⏰")

    while True:
        try:
            minuto_actual = datetime.now().minute
            if minuto_actual in MINUTOS_REGISTRO:
                if _registrar_lecturas():
                    count += 1
                    print(f"Lectura número: {count}", flush=True)
                time.sleep(ESPERA_POST_REGISTRO_SEG)
            else:
                pir.promedio_pir()
                time.sleep(ESPERA_LECTURA_PIR_SEG)
        except Exception as exc:
            print(f"Error en el bucle principal: {exc}")
            time.sleep(ESPERA_ERROR_SEG)