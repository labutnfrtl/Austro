from .db import ejecutar_con_reintentos, ejecutar_sentencia


def crear_tabla_PIR() -> None:
    """Crea la tabla PIR si no existe."""
    ejecutar_sentencia(
        """
        CREATE TABLE IF NOT EXISTS PIR (
            idSensor INTEGER,
            movimiento INTEGER,
            fecha_hora TEXT DEFAULT (datetime('now', 'localtime')),
            FOREIGN KEY (idSensor) REFERENCES Sensor(idSensor)
        )
        """
    )


def insertar_datos_PIR(
    idSensor: int,
    movimiento: float,
    reintentos: int = 5,
    espera: float = 1,
) -> None:
    """
    Inserta datos en la tabla PIR.
    Reintenta si la base de datos está bloqueada.
    """
    ejecutar_con_reintentos(
        """
        INSERT INTO PIR (idSensor, movimiento)
        VALUES (?, ?)
        """,
        (idSensor, movimiento),
        reintentos=reintentos,
        espera=espera,
    )