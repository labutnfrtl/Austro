from contextlib import closing

from .db import conectar, ejecutar_con_reintentos, ejecutar_sentencia


def crear_tabla_TH() -> None:
    """Crea la tabla TemperaturaHumedad si no existe."""
    ejecutar_sentencia(
        """
        CREATE TABLE IF NOT EXISTS TemperaturaHumedad (
            idSensor INTEGER,
            temperatura REAL,
            humedad REAL,
            fecha_hora TEXT DEFAULT (datetime('now', 'localtime')),
            FOREIGN KEY (idSensor) REFERENCES Sensor(idSensor)
        )
        """
    )


def insertar_datos_TH(
    idSensor: int,
    temperatura: float,
    humedad: float,
    reintentos: int = 5,
    espera: float = 1,
) -> None:
    """
    Inserta datos en la tabla TemperaturaHumedad.
    Reintenta si la base de datos está bloqueada.
    """
    ejecutar_con_reintentos(
        """
        INSERT INTO TemperaturaHumedad (idSensor, temperatura, humedad)
        VALUES (?, ?, ?)
        """,
        (idSensor, temperatura, humedad),
        reintentos=reintentos,
        espera=espera,
    )


def obtener_datos_TH() -> list[tuple]:
    """Retorna todos los registros almacenados en TemperaturaHumedad."""
    with closing(conectar()) as conexion:
        cursor = conexion.execute("SELECT * FROM TemperaturaHumedad")
        return cursor.fetchall()


def limpiar_tabla_TH() -> None:
    """Elimina todos los registros de la tabla TemperaturaHumedad."""
    ejecutar_sentencia("DELETE FROM TemperaturaHumedad")
