import database.ldr as ldr
import database.mq7 as mq7
import database.pir as pir
import database.sensores as sensores
import database.temperaturahumedad as th


def inicializar_db() -> None:
    """Crea todas las tablas necesarias e inicializa el catálogo de sensores."""
    print("Inicializando la base de datos...")
    sensores.crear_tabla_sensor()
    sensores.inicializar_sensores()
    th.crear_tabla_TH()
    mq7.crear_tabla_MQ7()
    pir.crear_tabla_PIR()
    ldr.crear_tabla_LDR()
