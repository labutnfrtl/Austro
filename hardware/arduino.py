import time

from config.config import config

PUERTO = config["arduino"]["puerto"]
VELOCIDAD = config["arduino"]["baudrate"]
ENTORNO = config["entorno"]["sin_conexion"]

TIMEOUT_SERIAL_SEG = 2
ESPERA_ESTABILIZACION_SEG = 2
SEPARADOR_DATOS = ";"


def leer_datos() -> list[str]:
    """Lee una trama del Arduino y la devuelve separada en una lista de strings."""
    linea = leer_arduino()
    texto = linea.decode("utf-8").strip()
    if not texto:
        return []
    return texto.split(SEPARADOR_DATOS)


def leer_arduino() -> bytes:
    """Selecciona lectura simulada o real según la configuración de entorno."""
    if ENTORNO:
        return leer_arduino_mock()
    return leer_arduino_real()


def leer_arduino_real() -> bytes:
    """Lee una línea de datos desde el puerto serie configurado."""
    import serial

    arduino = None
    try:
        arduino = serial.Serial(PUERTO, VELOCIDAD, timeout=TIMEOUT_SERIAL_SEG)
        time.sleep(ESPERA_ESTABILIZACION_SEG)
        return arduino.readline()
    except Exception as exc:
        print(f"Error al leer del Arduino: {exc}")
        return b""
    finally:
        if arduino is not None:
            try:
                arduino.close()
            except Exception:
                pass


def leer_arduino_mock(n: int = 10) -> bytes:
    """
    Simula la lectura de datos del Arduino generando valores
    del 0 al n-1 como strings separados por ';'.
    """
    valores = [str(i) for i in range(n)]
    linea = SEPARADOR_DATOS.join(valores)
    return linea.encode("ascii")


# Alias mantenido por compatibilidad hacia atrás
leer_arduino_mook = leer_arduino_mock
