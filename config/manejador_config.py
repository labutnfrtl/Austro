import json
import os
import shutil
from typing import Any

BASE_DIR = os.path.dirname(__file__)
DEFAULT_CONFIG_PATH = os.path.join(BASE_DIR, "config.json")
DEFAULT_EXAMPLE_PATH = os.path.join(BASE_DIR, "config.example.json")


def merge_dicts(ejemplo: dict[str, Any], actual: dict[str, Any]) -> bool:
    """
    Fusiona recursivamente dos diccionarios:
    - Agrega claves que falten en 'actual'.
    - Si la clave existe y ambos valores son dicts, aplica merge recursivo.

    Retorna True si se modificó 'actual', False en caso contrario.
    """
    actualizado = False
    for key, value in ejemplo.items():
        if key not in actual:
            actual[key] = value
            actualizado = True
        elif isinstance(value, dict) and isinstance(actual[key], dict):
            if merge_dicts(value, actual[key]):
                actualizado = True
    return actualizado


def inicializar_config(
    path_config: str = DEFAULT_CONFIG_PATH,
    path_ejemplo: str = DEFAULT_EXAMPLE_PATH,
) -> dict[str, Any]:
    """
    Verifica si config.json existe. Si no existe, lo crea a partir del ejemplo.
    Si existe, agrega las claves que falten del ejemplo sin borrar las existentes.
    """
    if not os.path.exists(path_config):
        if os.path.exists(path_ejemplo):
            shutil.copy(path_ejemplo, path_config)
            print(f"[INFO] '{path_config}' creado a partir de '{path_ejemplo}'.")
        else:
            raise FileNotFoundError(
                f"No se encontró '{path_config}' ni '{path_ejemplo}'."
            )

    with open(path_config, "r", encoding="utf-8") as archivo_config:
        config = json.load(archivo_config)

    with open(path_ejemplo, "r", encoding="utf-8") as archivo_ejemplo:
        ejemplo = json.load(archivo_ejemplo)

    se_actualizo = merge_dicts(ejemplo, config)

    if se_actualizo:
        with open(path_config, "w", encoding="utf-8") as archivo_config:
            json.dump(config, archivo_config, indent=4)
        print("[INFO] Se actualizaron claves faltantes en 'config.json'.")

    return config
