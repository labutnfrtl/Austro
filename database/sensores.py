from .db import ejecutar_muchas, ejecutar_sentencia

SENSORES_INICIALES = [
    (1, "DTH11-1", "Sensor en parte inferior"),
    (2, "DTH11-2", "Sensor en parte superior"),
    (3, "DTH11-3", "Sensor en parte medio"),
    (4, "MQ-7", "Sensor de gas MQ-7"),
    (5, "PIR", "Sensor de movimiento PIR"),
    (6, "LDR", "Sensor de luz LDR"),
]


def crear_tabla_sensor() -> None:
    """Crea la tabla Sensor si no existe."""
    ejecutar_sentencia(
        """
        CREATE TABLE IF NOT EXISTS Sensor (
            idSensor INTEGER PRIMARY KEY,
            nombre TEXT NOT NULL,
            descripcion TEXT
        )
        """
    )


def inicializar_sensores() -> None:
    """Inserta o actualiza el catálogo base de sensores en la base de datos."""
    ejecutar_muchas(
        """
        INSERT OR REPLACE INTO Sensor (idSensor, nombre, descripcion)
        VALUES (?, ?, ?)
        """,
        SENSORES_INICIALES,
    )
