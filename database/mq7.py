from .db import ejecutar_con_reintentos, ejecutar_sentencia


def crear_tabla_MQ7() -> None:
    """Crea la tabla MQ7 si no existe."""
    ejecutar_sentencia(
        """
        CREATE TABLE IF NOT EXISTS MQ7 (
            idSensor INTEGER,
            CO REAL,
            fecha_hora TEXT DEFAULT (datetime('now', 'localtime')),
            FOREIGN KEY (idSensor) REFERENCES Sensor(idSensor)
        )
        """
    )


def insertar_datos_MQ7(
    idSensor: int,
    CO: float,
    reintentos: int = 5,
    espera: float = 1,
) -> None:
    """
    Inserta datos en la tabla MQ7.
    Reintenta si la base de datos está bloqueada.
    """
    ejecutar_con_reintentos(
        """
        INSERT INTO MQ7 (idSensor, CO)
        VALUES (?, ?)
        """,
        (idSensor, CO),
        reintentos=reintentos,
        espera=espera,
    )
