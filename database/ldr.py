from .db import ejecutar_con_reintentos, ejecutar_sentencia


def crear_tabla_LDR() -> None:
    """Crea la tabla LDR si no existe."""
    ejecutar_sentencia(
        """
        CREATE TABLE IF NOT EXISTS LDR (
            idSensor INTEGER,
            luminosidad REAL,
            fecha_hora TEXT DEFAULT (datetime('now', 'localtime')),
            FOREIGN KEY (idSensor) REFERENCES Sensor(idSensor)
        )
        """
    )


def insertar_datos_LDR(
    idSensor: int,
    luminosidad: float,
    reintentos: int = 5,
    espera: float = 1,
) -> None:
    """
    Inserta datos en la tabla LDR.
    Reintenta si la base de datos está bloqueada.
    """
    ejecutar_con_reintentos(
        """
        INSERT INTO LDR (idSensor, luminosidad)
        VALUES (?, ?)
        """,
        (idSensor, luminosidad),
        reintentos=reintentos,
        espera=espera,
    )