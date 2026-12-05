from contextlib import closing
import sqlite3 as sql
import time
from typing import Iterable, Sequence

from config.config import config

NOMBRE_DB = (
    "registros_ejemplo.db"
    if config["entorno"]["sin_conexion"]
    else "registros.db"
)
# Alias mantenido por compatibilidad hacia atrás
NOOMBRE_DB = NOMBRE_DB


def conectar(timeout: float = 5) -> sql.Connection:
    """Abre y retorna una conexión a la base de datos SQLite configurada."""
    return sql.connect(NOMBRE_DB, timeout=timeout)


def ejecutar_sentencia(consulta: str, parametros: Sequence = ()) -> None:
    """Ejecuta una sentencia SQL (DDL/DML) asegurando commit y cierre de conexión."""
    with closing(conectar()) as conexion:
        with conexion:
            conexion.execute(consulta, parametros)


def ejecutar_muchas(consulta: str, filas: Iterable[Sequence]) -> None:
    """Ejecuta múltiples inserciones/actualizaciones en una sola transacción."""
    with closing(conectar()) as conexion:
        with conexion:
            conexion.executemany(consulta, filas)


def ejecutar_con_reintentos(
    consulta: str,
    parametros: Sequence = (),
    reintentos: int = 5,
    espera: float = 1,
    timeout: float = 10,
) -> None:
    """
    Ejecuta una sentencia SQL reintentando si la base de datos está bloqueada.
    """
    for intento in range(reintentos):
        try:
            with closing(conectar(timeout=timeout)) as conexion:
                with conexion:
                    conexion.execute(consulta, parametros)
            return
        except sql.OperationalError as exc:
            if "database is locked" in str(exc):
                print(
                    f"[DB] Base de datos bloqueada, reintentando "
                    f"({intento + 1}/{reintentos})..."
                )
                time.sleep(espera)
            else:
                print(f"[DB] Error inesperado: {exc}")
                raise
        except Exception as exc:
            print(f"[DB] Error al insertar datos: {exc}")
            raise

    print(
        "[DB] No se pudo insertar datos después de varios intentos "
        "por base de datos bloqueada."
    )